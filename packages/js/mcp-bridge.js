// stdio <-> Streamable HTTP bridge, so clients that only run local MCP servers (Claude Desktop config
// files, some IDEs and agent frameworks) can use the hosted Penny Records server:
//   { "command": "npx", "args": ["-y", "penny-records", "mcp"], "env": { "PENNY_RECORDS_API_KEY": "..." } }
// Each JSON-RPC line from stdin is POSTed to the server; each reply (JSON or server-sent events) is
// written to stdout as one line. Logs go to stderr only, since stdout belongs to the protocol.
import { createInterface } from "node:readline";
import { MCP_URL, VERSION } from "./index.js";

export async function runBridge({ url = process.env.PENNY_RECORDS_MCP_URL ?? MCP_URL, apiKey = process.env.PENNY_RECORDS_API_KEY ?? process.env.PENNY_KEY, fetchImpl = globalThis.fetch, input = process.stdin, output = process.stdout, log = (m) => process.stderr.write(`[penny-records] ${m}\n`) } = {}) {
  if (!apiKey) log("No PENNY_RECORDS_API_KEY set: tool calls will fail. Get a key with 100 free calls at https://pennyrecords.com/account");
  let sessionId;
  let protocolVersion;
  const send = (msg) => output.write(JSON.stringify(msg) + "\n");
  const fail = (id, message, code = -32000) => id !== undefined && id !== null && send({ jsonrpc: "2.0", id, error: { code, message } });

  async function forward(line) {
    let msg;
    try {
      msg = JSON.parse(line);
    } catch {
      return send({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } });
    }
    const ids = (Array.isArray(msg) ? msg : [msg]).map((m) => m?.id).filter((id) => id !== undefined && id !== null);
    const headers = {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
      "User-Agent": `penny-records-js/${VERSION} (stdio bridge)`,
      ...(apiKey ? { Authorization: `Bearer ${apiKey}` } : {}),
      ...(sessionId ? { "mcp-session-id": sessionId } : {}),
      ...(protocolVersion ? { "mcp-protocol-version": protocolVersion } : {}),
    };
    let res;
    try {
      res = await fetchImpl(url, { method: "POST", headers, body: line });
    } catch (e) {
      return ids.forEach((id) => fail(id, `Could not reach ${url}: ${e?.message ?? e}`));
    }
    const sid = res.headers.get("mcp-session-id");
    if (sid) sessionId = sid;
    if (res.status === 202 || res.status === 204) return;
    const type = res.headers.get("content-type") ?? "";
    if (!res.ok && !type.includes("json") && !type.includes("event-stream")) {
      const hint = res.status === 401 ? " Check PENNY_RECORDS_API_KEY (https://pennyrecords.com/account)." : "";
      return ids.forEach((id) => fail(id, `Penny Records answered HTTP ${res.status}.${hint}`));
    }
    const emit = (data) => {
      for (const m of Array.isArray(data) ? data : [data]) {
        if (m?.result?.protocolVersion) protocolVersion = m.result.protocolVersion;
        send(m);
      }
    };
    if (type.includes("text/event-stream")) {
      const text = await res.text();
      for (const event of text.split(/\r?\n\r?\n/)) {
        const data = event.split(/\r?\n/).filter((l) => l.startsWith("data:")).map((l) => l.slice(5).replace(/^ /, "")).join("\n");
        if (data) {
          try {
            emit(JSON.parse(data));
          } catch {
            /* keep-alive or comment */
          }
        }
      }
    } else {
      const text = await res.text();
      try {
        emit(JSON.parse(text));
      } catch {
        ids.forEach((id) => fail(id, `Unexpected answer from Penny Records (HTTP ${res.status}).`));
      }
    }
  }

  // Requests run in order, so the server sees initialize before anything else.
  let chain = Promise.resolve();
  const rl = createInterface({ input, crlfDelay: Infinity });
  rl.on("line", (line) => {
    if (!line.trim()) return;
    chain = chain.then(() => forward(line)).catch((e) => log(String(e?.stack ?? e)));
  });
  await new Promise((resolve) => rl.on("close", resolve));
  await chain;
  if (sessionId) {
    try {
      await fetchImpl(url, { method: "DELETE", headers: { "mcp-session-id": sessionId, ...(apiKey ? { Authorization: `Bearer ${apiKey}` } : {}) } });
    } catch {
      /* closing anyway */
    }
  }
}
