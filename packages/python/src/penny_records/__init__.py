"""Penny Records: business, industry and public records for AI agents, sold by the call.

    from penny_records import PennyRecords
    pr = PennyRecords()  # reads PENNY_RECORDS_API_KEY
    pr.find_tool("is this contractor licensed in Florida")
    pr.call("get_flood_zone", address="10 Ocean Ave, Milford, CT 06460")

Standard library only. Every answer includes "sources": links to where the data came from.
Failed calls are never charged. Keep your key server-side.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

__version__ = "0.1.0"
__all__ = ["PennyRecords", "PennyRecordsError", "API_ORIGIN", "MCP_URL", "__version__"]

API_ORIGIN = "https://api.pennyrecords.com"
MCP_URL = API_ORIGIN + "/mcp"
KEY_HELP = "Set PENNY_RECORDS_API_KEY (get a key with 100 free calls at https://pennyrecords.com/account)."


class PennyRecordsError(Exception):
    """An API error. status 401 = missing or bad key, 402 = out of free calls and credit."""

    def __init__(self, message: str, status: Optional[int] = None, charged: bool = False, retry: bool = False, body: Any = None):
        super().__init__(message)
        self.status = status
        self.charged = charged  # failed calls are never charged
        self.retry = retry  # the source was briefly unavailable; a retry may work
        self.body = body


class PennyRecords:
    def __init__(self, api_key: Optional[str] = None, base_url: str = API_ORIGIN, timeout: float = 60.0, user_agent: Optional[str] = None):
        self.api_key = api_key or os.environ.get("PENNY_RECORDS_API_KEY") or os.environ.get("PENNY_KEY")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.user_agent = user_agent or "penny-records-python/" + __version__
        self._routes: Optional[Dict[str, Dict[str, Any]]] = None

    def _send(self, method: str, path: str, body: Optional[Dict[str, Any]] = None) -> Any:
        headers = {"Accept": "application/json", "User-Agent": self.user_agent}
        if self.api_key:
            headers["Authorization"] = "Bearer " + self.api_key
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode()
        req = urllib.request.Request(self.base_url + path, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as res:
                text = res.read().decode("utf-8")
                return json.loads(text) if text else {}
        except urllib.error.HTTPError as e:
            text = e.read().decode("utf-8", "replace")
            try:
                payload = json.loads(text)
            except ValueError:
                payload = {"error": text}
            msg = (payload.get("error") if isinstance(payload, dict) else None) or "HTTP %d" % e.code
            if e.code == 401 and not self.api_key:
                msg += " " + KEY_HELP
            raise PennyRecordsError(
                msg,
                status=e.code,
                charged=bool(isinstance(payload, dict) and payload.get("charged") is True),
                retry=bool(isinstance(payload, dict) and payload.get("retry")),
                body=payload,
            ) from None

    def list_tools(self) -> List[Dict[str, Any]]:
        """Every tool with its REST path and price in cents, read once from the public OpenAPI file."""
        if self._routes is None:
            spec = self._send("GET", "/openapi.json")
            routes: Dict[str, Dict[str, Any]] = {}
            for path, ops in (spec.get("paths") or {}).items():
                for method, op in ops.items():
                    if not isinstance(op, dict) or not op.get("operationId"):
                        continue
                    routes[op["operationId"]] = {
                        "name": op["operationId"],
                        "summary": op.get("summary", ""),
                        # Path inputs ({ticker}) may also go in the JSON body, so post to the bare path.
                        "path": re.sub(r"/\{[^}]+\}$", "", path),
                        "method": method.upper(),
                        "price_cents": op.get("x-price-usd-cents"),
                        "per_row": op.get("x-price-unit") == "row",
                    }
            self._routes = routes
        return list(self._routes.values())

    def find_tool(self, task: str, limit: Optional[int] = None) -> Dict[str, Any]:
        """Free. Describe the task in plain words; get the best tools with price, inputs and an example call."""
        args: Dict[str, Any] = {"task": task}
        if limit:
            args["limit"] = limit
        return self.call("find_tool", args)

    def call(self, tool: str, arguments: Optional[Dict[str, Any]] = None, **kwargs: Any) -> Dict[str, Any]:
        """Run any tool by its MCP name: call("get_financials", company="AAPL"). Arguments go in a POST body, never the URL."""
        self.list_tools()
        assert self._routes is not None
        route = self._routes.get(tool)
        if route is None:
            raise PennyRecordsError('Unknown tool "%s". Try find_tool("what you need") or see https://pennyrecords.com/tools.' % tool, status=404)
        args = dict(arguments or {})
        args.update(kwargs)
        return self._send("POST", route["path"], args)
