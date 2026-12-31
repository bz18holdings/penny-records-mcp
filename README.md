# Penny Records

**Business, industry and public records for AI agents, sold by the call.** One MCP server and REST API with 280+ tools over official US sources: SEC filings and company financials, 13F fund holdings, state licence boards, zoning, flood zones and hazard risk, FEMA and NOAA history, product and vehicle recalls, sanctions screening, charities and nonprofit financials, federal contracts and grants, jobs, wages, inflation, interest rates and more.

Every answer includes the source links it came from. Calls cost from 1¢, failed calls are free, and a new key starts with 100 free calls. No subscription required.

- Website: https://pennyrecords.com
- MCP server: `https://api.pennyrecords.com/mcp` (remote, streamable HTTP, OAuth or API key)
- REST + OpenAPI 3.1: https://api.pennyrecords.com/openapi.json
- Every tool and its price: [TOOLS.md](TOOLS.md) · https://pennyrecords.com/tools
- For agents: https://pennyrecords.com/llms.txt

This repository holds examples, connect guides, starter kits and the small `penny-records` client packages. The service itself is hosted.

## Connect in a minute

**Claude, ChatGPT, Gemini, Grok, Perplexity, Copilot, Meta AI:** add a custom connector with the address `https://api.pennyrecords.com/mcp`. Step-by-step guides: [connect/](connect/).

**Claude Code**

```bash
claude mcp add --transport http penny-records https://api.pennyrecords.com/mcp
```

**Cursor, VS Code, Windsurf, Codex CLI, Gemini CLI:** see [connect/editors.md](connect/editors.md).

**Claude Desktop config file, or any client that only runs local servers**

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

Get a key (100 free calls, no card): https://pennyrecords.com/account

## Call it from code

**Python** (`pip install penny-records`)

```python
from penny_records import PennyRecords

pr = PennyRecords()  # reads PENNY_RECORDS_API_KEY
print(pr.find_tool("is this contractor licensed in Florida"))   # free
zone = pr.call("get_flood_zone", address="10 Ocean Ave, Milford, CT 06460")
print(zone["sources"])
```

**JavaScript / TypeScript** (`npm install penny-records`)

```js
import { PennyRecords } from "penny-records";

const pr = new PennyRecords(); // reads PENNY_RECORDS_API_KEY; keep it server-side
const fin = await pr.call("get_financials", { company: "NVDA", period: "annual", periods: 4 });
console.log(fin.sources);
```

**Command line**

```bash
npx penny-records find "flood risk for a house"
npx penny-records call get_flood_zone address="10 Ocean Ave, Milford, CT 06460"
uvx penny-records tools recall
```

**curl**

```bash
curl -H "Authorization: Bearer $PENNY_RECORDS_API_KEY" \
  "https://api.pennyrecords.com/v1/flood/zone?address=10%20Ocean%20Ave,%20Milford,%20CT%2006460"
```

More: [examples/rest](examples/rest) · [examples/frameworks](examples/frameworks) (LangChain, LlamaIndex, CrewAI, Vercel AI SDK, OpenAI Agents SDK) · [connect/developers.md](connect/developers.md) (OpenAI, xAI, Gemini and Claude APIs).

## What agents use it for

| Job | Tools to start with |
| --- | --- |
| Check a business before paying it | `verify_business`, `vet_business`, `vet_contractor`, `screen_name` |
| Research a public company | `get_company_brief`, `get_financials`, `search_filings`, `get_fund_holdings` |
| Size up an address or a place | `get_address_report`, `get_flood_zone`, `get_area_profile`, `rank_counties_for` |
| Is it safe to buy | `check_product_safety`, `get_vehicle_recalls` |
| Economy and rates | `get_economy_snapshot`, `get_rates_snapshot`, `get_inflation`, `get_unemployment` |
| Fact-check a draft | `check_fact`, `check_fair_price` |
| Enrich a spreadsheet | `enrich_list`, `clean_address`, `lookup_industry_code` |
| Not sure | `find_tool` (free): describe the task in plain words |

Fewer tools in context: connect to one dataset (`https://api.pennyrecords.com/sec/mcp`, `/flood/mcp`, ...) or to `/lite/mcp`, where `find_tool`, `get_tool_schema` and `call_tool` reach every tool.

## Starter kits

Copy-paste prompts that build a small working app on Penny Records in Claude, ChatGPT, Cursor, Lovable, Bolt, Replit or a no-code tool: a property risk one-pager, a federal bid digest, a contractor check form, a spreadsheet enricher and more. See [kits/](kits/).

## Good to know

- Data is as published or filed with the source agency. Penny Records is not affiliated with or endorsed by any government agency.
- Results are research data, not investment, legal, medical, insurance or credit advice. Screening and licence results are possible matches for a person to review.
- Prices are per call and shown on every tool; a few tools price per row. Live prices: https://pennyrecords.com/pricing
- Terms: https://pennyrecords.com/terms · Privacy: https://pennyrecords.com/privacy · Status: https://pennyrecords.com/status
- Questions: data@pennyrecords.com

The examples and packages in this repository are MIT licensed. Use of the hosted service is under the Penny Records terms.
