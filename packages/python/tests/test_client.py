"""Runs against a local mock of the API: no network, no key, nothing charged. python -m unittest"""

import io
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from penny_records import PennyRecords, PennyRecordsError
from penny_records.mcp_bridge import run_bridge

SPEC = {
    "paths": {
        "/v1/catalog/find": {"get": {"operationId": "find_tool", "summary": "Find", "x-price-usd-cents": 0}},
        "/v1/sec/financials/{company}": {"get": {"operationId": "get_financials", "summary": "Fin", "x-price-usd-cents": 2}},
        "/v1/lists/enrich": {"post": {"operationId": "enrich_list", "summary": "Enrich", "x-price-usd-cents": 2, "x-price-unit": "row"}},
    }
}
SEEN = []


class Mock(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _out(self, status, body=None, ctype="application/json", headers=None):
        self.send_response(status)
        self.send_header("content-type", ctype)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        data = (body if isinstance(body, str) else json.dumps(body)).encode() if body is not None else b""
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _record(self):
        n = int(self.headers.get("content-length") or 0)
        body = self.rfile.read(n).decode() if n else ""
        SEEN.append({"method": self.command, "path": self.path, "auth": self.headers.get("authorization"), "session": self.headers.get("mcp-session-id"), "pv": self.headers.get("mcp-protocol-version"), "body": body})
        return body

    def do_GET(self):
        self._record()
        if self.path == "/openapi.json":
            return self._out(200, SPEC)
        self._out(404, {"error": "Not found"})

    def do_DELETE(self):
        self._record()
        self._out(200, {})

    def do_POST(self):
        body = self._record()
        if self.path == "/v1/sec/financials":
            if not self.headers.get("authorization"):
                return self._out(401, {"error": "API key required.", "charged": False})
            return self._out(200, {"echo": json.loads(body), "sources": ["https://www.sec.gov/"]})
        if self.path == "/v1/catalog/find":
            return self._out(200, {"query": json.loads(body)["task"], "tools": []})
        if self.path == "/mcp":
            msg = json.loads(body)
            if "id" not in msg:
                return self._out(202)
            if msg["method"] == "initialize":
                return self._out(200, {"jsonrpc": "2.0", "id": msg["id"], "result": {"protocolVersion": "2025-11-25", "serverInfo": {"name": "mock"}}}, headers={"mcp-session-id": "s1"})
            event = "event: message\ndata: %s\n\n" % json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": {"session": self.headers.get("mcp-session-id"), "pv": self.headers.get("mcp-protocol-version")}})
            return self._out(200, event, ctype="text/event-stream")
        self._out(404, {"error": "Not found"})


class ClientTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Mock)
        cls.origin = "http://127.0.0.1:%d" % cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        SEEN.clear()

    def test_call_posts_json_with_key(self):
        pr = PennyRecords(api_key="pr_test_x", base_url=self.origin)
        out = pr.call("get_financials", company="AAPL", years=3)
        self.assertEqual(out["echo"], {"company": "AAPL", "years": 3})
        call = [s for s in SEEN if s["path"] == "/v1/sec/financials"][0]
        self.assertEqual((call["method"], call["auth"]), ("POST", "Bearer pr_test_x"))
        self.assertTrue([t for t in pr.list_tools() if t["name"] == "enrich_list"][0]["per_row"])
        self.assertEqual(pr.find_tool("flood risk")["query"], "flood risk")
        self.assertEqual(len([s for s in SEEN if s["path"] == "/openapi.json"]), 1)

    def test_errors(self):
        pr = PennyRecords(base_url=self.origin)
        pr.api_key = None
        with self.assertRaises(PennyRecordsError) as e:
            pr.call("get_financials", company="AAPL")
        self.assertEqual(e.exception.status, 401)
        self.assertFalse(e.exception.charged)
        self.assertIn("pennyrecords.com/account", str(e.exception))
        with self.assertRaises(PennyRecordsError) as e:
            pr.call("no_such_tool")
        self.assertEqual(e.exception.status, 404)

    def test_bridge(self):
        lines = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        ]
        out = io.StringIO()
        run_bridge(url=self.origin + "/mcp", api_key="pr_test_x", stdin=io.StringIO("\n".join(json.dumps(l) for l in lines) + "\n"), stdout=out)
        got = [json.loads(l) for l in out.getvalue().strip().split("\n")]
        self.assertEqual(len(got), 2)
        self.assertEqual(got[0]["result"]["serverInfo"]["name"], "mock")
        self.assertEqual(got[1]["result"], {"session": "s1", "pv": "2025-11-25"})
        self.assertTrue(any(s["method"] == "DELETE" and s["session"] == "s1" for s in SEEN))


if __name__ == "__main__":
    unittest.main()
