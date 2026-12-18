#!/usr/bin/env node
// penny-records: find and call Penny Records tools from the command line, or bridge a local MCP client.
import { PennyRecords, PennyRecordsError, MCP_URL, VERSION } from "../index.js";

const HELP = `penny-records ${VERSION}: business, industry and public records for AI agents, sold by the call.

Usage:
  penny-records find "<what you need>"       Free. Best tools for a task, with price and an example call
  penny-records call <tool> [key=value ...]   Run a tool (or pass --json '{"key":"value"}')
  penny-records tools [word]                  List tools and prices
  penny-records mcp                           stdio MCP server that bridges to ${MCP_URL}
  penny-records config [client]               Print MCP config (claude-desktop, cursor, vscode, windsurf, claude-code)

Set PENNY_RECORDS_API_KEY first. New keys start with 100 free calls: https://pennyrecords.com/account
Every answer includes the source links it came from. Failed calls are free.`;

const CONFIGS = {
  "claude-desktop": { mcpServers: { "penny-records": { command: "npx", args: ["-y", "penny-records", "mcp"], env: { PENNY_RECORDS_API_KEY: "pr_live_..." } } } },
  cursor: { mcpServers: { "penny-records": { url: MCP_URL, headers: { Authorization: "Bearer ${env:PENNY_RECORDS_API_KEY}" } } } },
  vscode: { servers: { "penny-records": { type: "http", url: MCP_URL } } },
  windsurf: { mcpServers: { "penny-records": { serverUrl: MCP_URL, headers: { Authorization: "Bearer ${env:PENNY_RECORDS_API_KEY}" } } } },
};

function parseArgs(rest) {
  const out = {};
  for (let i = 0; i < rest.length; i++) {
    const a = rest[i];
    if (a === "--json") Object.assign(out, JSON.parse(rest[++i] ?? "{}"));
    else if (a.includes("=")) {
      const [k, ...v] = a.split("=");
      const raw = v.join("=");
      out[k.replace(/^--/, "")] = /^-?\d+(\.\d+)?$/.test(raw) ? Number(raw) : raw === "true" ? true : raw === "false" ? false : raw;
    }
  }
  return out;
}

async function main(argv) {
  const [cmd, ...rest] = argv;
  if (!cmd || cmd === "help" || cmd === "--help" || cmd === "-h") return console.log(HELP);
  if (cmd === "--version" || cmd === "-v") return console.log(VERSION);
  if (cmd === "mcp") {
    const { runBridge } = await import("../mcp-bridge.js");
    return runBridge();
  }
  if (cmd === "config") {
    const client = rest[0] ?? "claude-desktop";
    if (client === "claude-code") return console.log(`claude mcp add --transport http penny-records ${MCP_URL} --header "Authorization: Bearer $PENNY_RECORDS_API_KEY"`);
    const cfg = CONFIGS[client];
    if (!cfg) throw new Error(`Unknown client "${client}". One of: ${[...Object.keys(CONFIGS), "claude-code"].join(", ")}`);
    return console.log(JSON.stringify(cfg, null, 2));
  }
  const pr = new PennyRecords();
  if (cmd === "find") return console.log(JSON.stringify(await pr.findTool(rest.join(" ")), null, 2));
  if (cmd === "tools") {
    const word = (rest[0] ?? "").toLowerCase();
    for (const t of await pr.listTools()) {
      if (word && !`${t.name} ${t.summary}`.toLowerCase().includes(word)) continue;
      const price = !t.priceCents ? "free" : `${t.priceCents}¢${t.perRow ? "/row" : ""}`;
      console.log(`${t.name.padEnd(36)} ${price.padStart(8)}  ${t.summary}`);
    }
    return;
  }
  if (cmd === "call") {
    const [tool, ...kv] = rest;
    if (!tool) throw new Error("Name a tool: penny-records call get_flood_zone address=\"10 Ocean Ave, Milford, CT 06460\"");
    return console.log(JSON.stringify(await pr.call(tool, parseArgs(kv)), null, 2));
  }
  throw new Error(`Unknown command "${cmd}".\n\n${HELP}`);
}

main(process.argv.slice(2)).catch((e) => {
  console.error(e instanceof PennyRecordsError ? `Error (${e.status ?? "network"}${e.charged ? "" : ", not charged"}): ${e.message}` : String(e?.message ?? e));
  process.exit(1);
});
