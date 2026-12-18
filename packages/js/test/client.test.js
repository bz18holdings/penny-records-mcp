// Runs against a local mock of the API: no network, no key, nothing charged.
import { test } from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:http";
import { PassThrough } from "node:stream";
import { PennyRecords, PennyRecordsError } from "../index.js";
import { runBridge } from "../mcp-bridge.js";

const SPEC = {
  openapi: "3.1.0",
  paths: {
    "/v1/catalog/find": { get: { operationId: "find_tool", summary: "Find a tool", "x-price-usd-cents": 0 } },
    "/v1/sec/financials/{company}": { get: { operationId: "get_financials", summary: "Financials", "x-price-usd-cents": 2 } },
    "/v1/lists/enrich": { post: { operationId: "enrich_list", summary: "Enrich", "x-price-usd-cents": 2, "x-price-unit": "row" } },
  },
};

function mockApi() {
  const seen = [];
  let sessions = 0;
  const server = createServer(async (req, res) => {
    let body = "";
    for await (const c of req) body += c;
    seen.push({ method: req.method, url: req.url, auth: req.headers.authorization, session: req.headers["mcp-session-id"], body });
    if (req.url === "/openapi.json") return res.writeHead(200, { "content-type": "application/json" }).end(JSON.stringify(SPEC));
    if (req.url === "/v1/sec/financials") {
      if (!req.headers.authorization) return res.writeHead(401, { "content-type": "application/json" }).end(JSON.stringify({ error: "API key required.", charged: false }));
      return res.writeHead(200, { "content-type": "application/json" }).end(JSON.stringify({ echo: JSON.parse(body), sources: ["https://www.sec.gov/"] }));
    }
    if (req.url === "/v1/catalog/find") return res.writeHead(200, { "content-type": "application/json" }).end(JSON.stringify({ query: JSON.parse(body).task, tools: [] }));
    if (req.url === "/mcp" && req.method === "POST") {
      const msg = JSON.parse(body);
      if (msg.id === undefined) return res.writeHead(202).end();
      if (msg.method === "initialize") {
        res.writeHead(200, { "content-type": "application/json", "mcp-session-id": `s${++sessions}` });
        return res.end(JSON.stringify({ jsonrpc: "2.0", id: msg.id, result: { protocolVersion: "2025-11-25", capabilities: {}, serverInfo: { name: "mock" } } }));
      }
      res.writeHead(200, { "content-type": "text/event-stream" });
      return res.end(`event: message\ndata: ${JSON.stringify({ jsonrpc: "2.0", id: msg.id, result: { tools: [{ name: "find_tool" }], session: req.headers["mcp-session-id"], pv: req.headers["mcp-protocol-version"] } })}\n\n`);
    }
    if (req.method === "DELETE") return res.writeHead(200).end();
    res.writeHead(404, { "content-type": "application/json" }).end(JSON.stringify({ error: "Not found" }));
  });
  return new Promise((resolve) => server.listen(0, "127.0.0.1", () => resolve({ server, seen, origin: `http://127.0.0.1:${server.address().port}` })));
}

test("call posts arguments as JSON to the tool's REST path, with the key", async () => {
  const { server, seen, origin } = await mockApi();
  try {
    const pr = new PennyRecords({ apiKey: "pr_test_x", baseUrl: origin });
    const out = await pr.call("get_financials", { company: "AAPL", years: 3 });
    assert.deepEqual(out.echo, { company: "AAPL", years: 3 });
    const call = seen.find((s) => s.url === "/v1/sec/financials");
    assert.equal(call.method, "POST");
    assert.equal(call.auth, "Bearer pr_test_x");
    const tools = await pr.listTools();
    assert.equal(tools.find((t) => t.name === "enrich_list").perRow, true);
    assert.equal(seen.filter((s) => s.url === "/openapi.json").length, 1, "the spec is read once");
    assert.equal((await pr.findTool("flood risk")).query, "flood risk");
  } finally {
    server.close();
  }
});

test("errors say whether anything was charged and how to get a key", async () => {
  const { server, origin } = await mockApi();
  try {
    const pr = new PennyRecords({ apiKey: undefined, baseUrl: origin });
    pr.apiKey = undefined;
    await assert.rejects(pr.call("get_financials", { company: "AAPL" }), (e) => e instanceof PennyRecordsError && e.status === 401 && e.charged === false && /pennyrecords\.com\/account/.test(e.message));
    await assert.rejects(pr.call("no_such_tool"), (e) => e.status === 404);
  } finally {
    server.close();
  }
});

test("stdio bridge relays JSON and SSE answers, keeps the session, skips notifications", async () => {
  const { server, seen, origin } = await mockApi();
  try {
    const input = new PassThrough();
    const output = new PassThrough();
    let out = "";
    output.on("data", (c) => (out += c));
    const done = runBridge({ url: `${origin}/mcp`, apiKey: "pr_test_x", input, output, log: () => {} });
    input.write(JSON.stringify({ jsonrpc: "2.0", id: 1, method: "initialize", params: {} }) + "\n");
    input.write(JSON.stringify({ jsonrpc: "2.0", method: "notifications/initialized" }) + "\n");
    input.write(JSON.stringify({ jsonrpc: "2.0", id: 2, method: "tools/list" }) + "\n");
    input.end();
    await done;
    const lines = out.trim().split("\n").map((l) => JSON.parse(l));
    assert.equal(lines.length, 2);
    assert.equal(lines[0].result.serverInfo.name, "mock");
    assert.equal(lines[1].id, 2);
    assert.equal(lines[1].result.session, "s1");
    assert.equal(lines[1].result.pv, "2025-11-25");
    assert.ok(seen.some((s) => s.method === "DELETE" && s.session === "s1"));
    assert.ok(seen.filter((s) => s.url === "/mcp").every((s) => s.auth === "Bearer pr_test_x"));
  } finally {
    server.close();
  }
});
