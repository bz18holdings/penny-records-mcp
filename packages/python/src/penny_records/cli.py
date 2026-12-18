"""penny-records command line: find and call tools, or bridge a local MCP client."""

from __future__ import annotations

import json
import sys
from typing import Any, Dict, List

from . import MCP_URL, PennyRecords, PennyRecordsError, __version__

HELP = """penny-records %s: business, industry and public records for AI agents, sold by the call.

Usage:
  penny-records find "<what you need>"       Free. Best tools for a task, with price and an example call
  penny-records call <tool> [key=value ...]   Run a tool (or pass --json '{"key":"value"}')
  penny-records tools [word]                  List tools and prices
  penny-records mcp                           stdio MCP server that bridges to %s
  penny-records config [client]               Print MCP config (claude-desktop, cursor, vscode, windsurf, claude-code)

Set PENNY_RECORDS_API_KEY first. New keys start with 100 free calls: https://pennyrecords.com/account
Every answer includes the source links it came from. Failed calls are free.""" % (__version__, MCP_URL)

CONFIGS: Dict[str, Any] = {
    "claude-desktop": {"mcpServers": {"penny-records": {"command": "uvx", "args": ["penny-records", "mcp"], "env": {"PENNY_RECORDS_API_KEY": "pr_live_..."}}}},
    "cursor": {"mcpServers": {"penny-records": {"url": MCP_URL, "headers": {"Authorization": "Bearer ${env:PENNY_RECORDS_API_KEY}"}}}},
    "vscode": {"servers": {"penny-records": {"type": "http", "url": MCP_URL}}},
    "windsurf": {"mcpServers": {"penny-records": {"serverUrl": MCP_URL, "headers": {"Authorization": "Bearer ${env:PENNY_RECORDS_API_KEY}"}}}},
}


def _value(raw: str) -> Any:
    if raw in ("true", "false"):
        return raw == "true"
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        return float(raw)
    except ValueError:
        return raw


def _parse(rest: List[str]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    i = 0
    while i < len(rest):
        a = rest[i]
        if a == "--json":
            i += 1
            out.update(json.loads(rest[i] if i < len(rest) else "{}"))
        elif "=" in a:
            k, v = a.split("=", 1)
            out[k.lstrip("-")] = _value(v)
        i += 1
    return out


def main(argv: List[str] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd, rest = (argv[0], argv[1:]) if argv else (None, [])
    try:
        if cmd in (None, "help", "--help", "-h"):
            print(HELP)
        elif cmd in ("--version", "-v"):
            print(__version__)
        elif cmd == "mcp":
            from .mcp_bridge import run_bridge

            run_bridge()
        elif cmd == "config":
            client = rest[0] if rest else "claude-desktop"
            if client == "claude-code":
                print('claude mcp add --transport http penny-records %s --header "Authorization: Bearer $PENNY_RECORDS_API_KEY"' % MCP_URL)
            elif client in CONFIGS:
                print(json.dumps(CONFIGS[client], indent=2))
            else:
                raise ValueError('Unknown client "%s". One of: %s' % (client, ", ".join(list(CONFIGS) + ["claude-code"])))
        elif cmd == "find":
            print(json.dumps(PennyRecords().find_tool(" ".join(rest)), indent=2))
        elif cmd == "tools":
            word = (rest[0] if rest else "").lower()
            for t in PennyRecords().list_tools():
                if word and word not in (t["name"] + " " + t["summary"]).lower():
                    continue
                price = "free" if not t["price_cents"] else "%s¢%s" % (t["price_cents"], "/row" if t["per_row"] else "")
                print("%-36s %8s  %s" % (t["name"], price, t["summary"]))
        elif cmd == "call":
            if not rest:
                raise ValueError('Name a tool: penny-records call get_flood_zone address="10 Ocean Ave, Milford, CT 06460"')
            print(json.dumps(PennyRecords().call(rest[0], _parse(rest[1:])), indent=2))
        else:
            raise ValueError('Unknown command "%s".\n\n%s' % (cmd, HELP))
    except PennyRecordsError as e:
        sys.stderr.write("Error (%s%s): %s\n" % (e.status or "network", "" if e.charged else ", not charged", e))
        return 1
    except ValueError as e:
        sys.stderr.write(str(e) + "\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
