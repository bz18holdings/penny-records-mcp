<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Lease expiry prospecting board

A board of upcoming lease expiries in a market, from federal leases and from tenant lists in securitized loans, alongside the market's occupancy, rent income trend and loan maturities.

For: Commercial real estate brokers and landlords.

Cost of one run: 8¢; the 100 free calls a new key starts with cover 33 runs.

## Tools in one run

- `search_federal_leases`: federal leases ending soon, with square feet. https://pennyrecords.com/tools/search_federal_leases.md
- `cre_market_stats`: occupancy, NOI change, cap rates and maturities. https://pennyrecords.com/tools/cre_market_stats.md
- `find_tenant_locations`: a named company's leased locations and expiries. https://pennyrecords.com/tools/find_tenant_locations.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: search_federal_leases, cre_market_stats, find_tenant_locations. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/federal-leases/search?city=denver&state=CO&expiring_within_months=36
  https://api.pennyrecords.com/v1/cre-properties/market?state=CA&city=san%20francisco&property_type=Office
  https://api.pennyrecords.com/v1/cre-properties/tenant?tenant=kroger
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Lease expiry board".
- Inputs: city and state (default Denver, CO), months ahead (default 36), and an optional tenant company name.
- Call search_federal_leases with city, state and expiring_within_months. Call cre_market_stats with state, city and property_type = "Office".
- If a tenant is given, call find_tenant_locations with tenant and state and add its locations to the board.
- Show a timeline of expiries by quarter and a market summary card.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Tenants are companies and government agencies, from public lease and securitization filings."
```

## What the app shows

- Building and tenant
- Square feet
- Lease expiry
- Market occupancy and NOI trend
- Source links

## Make it recurring

Run it monthly per market and highlight leases that moved inside the 24-month window.

Note: Tenants are companies and government agencies, from public lease and securitization filings.
