"""stdio <-> Streamable HTTP bridge for clients that only run local MCP servers:

    {"command": "uvx", "args": ["penny-records", "mcp"], "env": {"PENNY_RECORDS_API_KEY": "..."}}

Each JSON-RPC line from stdin is POSTed to the hosted server; each reply (JSON or server-sent events)
is written to stdout as one line. Logs go to stderr, since stdout belongs to the protocol.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import IO, Any, List, Optional

from . import MCP_URL, KEY_HELP, __version__


def _ids(msg: Any) -> List[Any]:
    items = msg if isinstance(msg, list) else [msg]
    return [m.get("id") for m in items if isinstance(m, dict) and m.get("id") is not None]


def run_bridge(url: Optional[str] = None, api_key: Optional[str] = None, stdin: Optional[IO[str]] = None, stdout: Optional[IO[str]] = None, timeout: float = 120.0) -> None:
    url = url or os.environ.get("PENNY_RECORDS_MCP_URL") or MCP_URL
    api_key = api_key or os.environ.get("PENNY_RECORDS_API_KEY") or os.environ.get("PENNY_KEY")
    stdin = stdin or sys.stdin
    stdout = stdout or sys.stdout
    if not api_key:
        sys.stderr.write("[penny-records] No PENNY_RECORDS_API_KEY set: tool calls will fail. " + KEY_HELP + "\n")
    session_id: Optional[str] = None
    protocol_version: Optional[str] = None

    def send(m: Any) -> None:
        stdout.write(json.dumps(m) + "\n")
        stdout.flush()

    def fail(ids: List[Any], message: str) -> None:
        for i in ids:
            send({"jsonrpc": "2.0", "id": i, "error": {"code": -32000, "message": message}})

    def emit(data: Any) -> None:
        nonlocal protocol_version
        for m in data if isinstance(data, list) else [data]:
            if isinstance(m, dict) and isinstance(m.get("result"), dict) and m["result"].get("protocolVersion"):
                protocol_version = m["result"]["protocolVersion"]
            send(m)

    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
            continue
        ids = _ids(msg)
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "penny-records-python/%s (stdio bridge)" % __version__,
        }
        if api_key:
            headers["Authorization"] = "Bearer " + api_key
        if session_id:
            headers["mcp-session-id"] = session_id
        if protocol_version:
            headers["mcp-protocol-version"] = protocol_version
        req = urllib.request.Request(url, data=line.encode(), headers=headers, method="POST")
        try:
            res = urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            res = e  # an error answer may still carry a JSON-RPC body
        except Exception as e:  # network failure
            fail(ids, "Could not reach %s: %s" % (url, e))
            continue
        with res:
            status = res.status if hasattr(res, "status") else res.code
            sid = res.headers.get("mcp-session-id")
            if sid:
                session_id = sid
            if status in (202, 204):
                continue
            ctype = res.headers.get("content-type") or ""
            body = res.read().decode("utf-8", "replace")
        if status >= 400 and "json" not in ctype and "event-stream" not in ctype:
            hint = " Check PENNY_RECORDS_API_KEY (https://pennyrecords.com/account)." if status == 401 else ""
            fail(ids, "Penny Records answered HTTP %d.%s" % (status, hint))
            continue
        if "text/event-stream" in ctype:
            for event in body.replace("\r\n", "\n").split("\n\n"):
                data = "\n".join(l[5:].lstrip(" ") for l in event.split("\n") if l.startswith("data:"))
                if data:
                    try:
                        emit(json.loads(data))
                    except ValueError:
                        pass
        else:
            try:
                emit(json.loads(body))
            except ValueError:
                fail(ids, "Unexpected answer from Penny Records (HTTP %d)." % status)

    if session_id:
        try:
            h = {"mcp-session-id": session_id}
            if api_key:
                h["Authorization"] = "Bearer " + api_key
            urllib.request.urlopen(urllib.request.Request(url, headers=h, method="DELETE"), timeout=10).close()
        except Exception:
            pass
