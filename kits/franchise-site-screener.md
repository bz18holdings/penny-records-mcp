<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Franchise and small-business site screener

Compare counties for a new location: supply and demand for the business, which SBA lenders are active there, how loans in that industry or brand have performed, and which chains are already nearby.

For: Franchise buyers, franchise development teams, SBA lenders and brokers.

Cost of one run: 14.2¢; the 100 free calls a new key starts with cover 25 runs.

## Tools in one run

- `screen_markets`: counties ranked by supply against demand and growth. https://pennyrecords.com/tools/screen_markets.md
- `rank_sba_lenders`: most active SBA lenders for the industry or brand. https://pennyrecords.com/tools/rank_sba_lenders.md
- `sba_loan_outcomes`: charge-off and paid-in-full rates. https://pennyrecords.com/tools/sba_loan_outcomes.md
- `chains_near`: chain stores near a candidate site. https://pennyrecords.com/tools/chains_near.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: screen_markets, rank_sba_lenders, sba_loan_outcomes, chains_near. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/markets?business=speech%20therapy&states=NC&states=SC
  https://api.pennyrecords.com/v1/sba-lending/lenders?state=OH&industry=restaurant
  https://api.pennyrecords.com/v1/sba-lending/outcomes?by=franchise&industry=restaurant
  https://api.pennyrecords.com/v1/chain-locations/near?lat=41.1414&lon=-73.2623&radius_miles=2&category=coffee
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Site screener" app.
- Inputs: business type (default "coffee shop"), optional franchise brand, one to six states, and optional candidate-site latitude and longitude.
- Call screen_markets with business and states. Call rank_sba_lenders with state (the first state) and industry or franchise. Call sba_loan_outcomes for the same industry or franchise.
- If a site is given, call chains_near with lat, lon, radius_miles = 2 and a category matching the business.
- Show four panels: markets, lenders, loan outcomes and nearby chains.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Market research from public records. Not lending or investment advice."
```

## What the app shows

- Top counties and their signals
- Active SBA lenders
- Loan outcomes for the industry or brand
- Chains near the site
- Source links

## Make it recurring

Re-run it monthly while a deal is live; SBA and chain data update during the year.

Note: Market research from public records. Not lending or investment advice.
