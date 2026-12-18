<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Public company one-pager

Enter a ticker and get a one-page brief: growth and margins, recent filings and 8-K events, institutional owners, disclosed lawsuits and hiring signals, each linked to its filing.

For: Investors, analysts, search funds and sales teams preparing for a meeting.

Cost of one run: 11¢; the 100 free calls a new key starts with cover 50 runs.

## Tools in one run

- `get_company_brief`: growth, margins, filings, owners, 8-K events, H-1B hiring. https://pennyrecords.com/tools/get_company_brief.md
- `get_legal_disclosures`: disclosed lawsuits, legal reserves and environmental liabilities. https://pennyrecords.com/tools/get_legal_disclosures.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: get_company_brief, get_legal_disclosures. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/company/NVDA
  https://api.pennyrecords.com/v1/company-records/legal/MMM
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Company one-pager" app.
- Input: a ticker or company name.
- Call get_company_brief with company and get_legal_disclosures with the same company, in parallel.
- Show a header with the company name and latest fiscal period, then sections for growth and margins (a small chart), recent filings and 8-K events, institutional owners, and legal disclosures.
- Every figure links to the filing it came from. Keep the footer "Data as filed. Not investment advice."

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Data as filed with the SEC. Not investment advice."
```

## What the app shows

- Revenue growth and margins
- Recent filings and 8-K events
- Top institutional owners and changes
- Disclosed legal matters
- Filing links

## Make it recurring

Re-run it the day after each earnings filing for the companies on your watchlist.

Note: Data as filed with the SEC. Not investment advice.
