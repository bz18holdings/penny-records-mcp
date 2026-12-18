<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Economy newsletter dashboard

A weekly dashboard or newsletter section with the latest inflation, jobs, jobless claims, Treasury yields, curve shape and the dollar, each with its change and release date.

For: Newsletter writers, advisers, finance teams and economics teachers.

Cost of one run: 8¢; the 100 free calls a new key starts with cover 33 runs.

## Tools in one run

- `get_economy_snapshot`: inflation, unemployment, jobs and pay, home prices, yields. https://pennyrecords.com/tools/get_economy_snapshot.md
- `get_rates_snapshot`: Treasury and real yields, curve shape, dollar, debt. https://pennyrecords.com/tools/get_rates_snapshot.md
- `get_jobless_claims`: weekly initial and continued claims. https://pennyrecords.com/tools/get_jobless_claims.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: get_economy_snapshot, get_rates_snapshot, get_jobless_claims. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/economy
  https://api.pennyrecords.com/v1/packs/rates
  https://api.pennyrecords.com/v1/jobless-claims/claims?state=CA
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build an "Economy this week" dashboard.
- Optional input: a two-letter state for local figures.
- Call get_economy_snapshot (with state if given), get_rates_snapshot and get_jobless_claims (with state if given), in parallel.
- Show tiles for each headline figure with its change and release date, a small yield-curve chart, and a 52-week jobless claims sparkline.
- Add "Copy as newsletter text": five plain sentences with a source link after each.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Research data only. Not investment advice."
```

## What the app shows

- Headline and core inflation
- Unemployment and payrolls
- Jobless claims trend
- Yield curve and spreads
- Release dates and sources

## Make it recurring

Schedule it for Friday morning, after the week's releases.

Note: Research data only. Not investment advice.
