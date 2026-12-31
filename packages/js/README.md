# penny-records

Business, industry and public records for AI agents, sold by the call. 280+ tools over official US sources: SEC filings and company financials, fund holdings, state licence boards, zoning, flood zones and hazard risk, product and vehicle recalls, sanctions screening, charities, federal contracts, jobs, wages, inflation and interest rates. Every answer includes the source links it came from.

This package is a zero-dependency client, a CLI, and a local MCP bridge for clients that only run stdio servers. The data service is hosted at https://pennyrecords.com.

```bash
npm install penny-records
export PENNY_RECORDS_API_KEY=pr_live_...   # 100 free calls: https://pennyrecords.com/account
```

## Client

```js
import { PennyRecords } from "penny-records";

const pr = new PennyRecords(); // reads PENNY_RECORDS_API_KEY; keep it server-side

// Free: which tool answers this?
const { tools } = await pr.findTool("is this contractor licensed in Florida");

// Run any tool by name. Arguments go in a POST body, never the URL.
const zone = await pr.call("get_flood_zone", { address: "10 Ocean Ave, Milford, CT 06460" });
console.log(zone.sources);
```

Errors are `PennyRecordsError` with `status`, `charged` (failed calls are never charged) and `retry`.

## MCP (Claude Desktop and other stdio clients)

```json
{
  "mcpServers": {
    "penny-records": {
      "command": "npx",
      "args": ["-y", "penny-records", "mcp"],
      "env": { "PENNY_RECORDS_API_KEY": "pr_live_..." }
    }
  }
}
```

Clients that support remote MCP can connect straight to `https://api.pennyrecords.com/mcp` instead. `npx penny-records config cursor` (or `vscode`, `windsurf`, `claude-code`) prints the config.

## CLI

```bash
npx penny-records find "flood risk for a house"
npx penny-records call get_financials company=NVDA period=annual periods=4
npx penny-records tools recall
```

## Links

Tools and prices: https://pennyrecords.com/tools · Docs: https://pennyrecords.com/docs · OpenAPI: https://api.pennyrecords.com/openapi.json · Terms: https://pennyrecords.com/terms

Data is as published by the source agency; Penny Records is not affiliated with or endorsed by any government agency. Research data, not investment, legal or insurance advice. MIT licensed (this package); the hosted service is under the Penny Records terms.
