<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Fund holdings watch

A watchlist of institutional managers that shows each quarter's new positions, adds, trims and exits, and who holds a stock you follow.

For: Investors, IR teams and financial writers.

Cost of one run: 26¢; the 100 free calls a new key starts with cover 25 runs.

## Tools in one run

- `get_fund_holdings` × 3: new, added and sold-out positions for each manager. https://pennyrecords.com/tools/get_fund_holdings.md
- `get_institutional_holders`: top holders of a stock and their changes. https://pennyrecords.com/tools/get_institutional_holders.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: get_fund_holdings, get_institutional_holders. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/13f/holdings?manager=berkshire%20hathaway&change=new
  https://api.pennyrecords.com/v1/13f/holders?security=nvidia&change=new
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Fund holdings watch" app.
- Inputs: up to three fund manager names and one ticker.
- For each manager, call get_fund_holdings with manager and sort = "change". Split the rows into new, added, reduced and sold out.
- Call get_institutional_holders for the ticker.
- Show one card per manager and a holders table for the ticker, each row linked to the 13F filing.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Data as filed on Form 13F, which lags each quarter by up to 45 days. Not investment advice."
```

## What the app shows

- Manager and quarter
- New positions and exits
- Biggest dollar changes
- Top holders of your stock
- Filing links

## Make it recurring

13F filings arrive within 45 days after each quarter: schedule it for mid-February, May, August and November.

Note: Data as filed on Form 13F, which lags each quarter by up to 45 days. Not investment advice.
