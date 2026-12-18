<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Federal bid digest

A weekly email or Slack digest of open federal notices that match your keywords, NAICS codes, states and set-asides, with the deadline and description of each.

For: Small contractors, BD teams and agencies that help businesses win government work.

Cost of one run: 8¢; the 100 free calls a new key starts with cover 16 runs.

## Tools in one run

- `search_contract_opportunities`: open notices by keyword, NAICS, state and set-aside. https://pennyrecords.com/tools/search_contract_opportunities.md
- `get_contract_opportunity` × 5: full description for the top five. https://pennyrecords.com/tools/get_contract_opportunity.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: search_contract_opportunities, get_contract_opportunity. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/opportunities/search?q=janitorial&state=CT&set_aside=SBA
  https://api.pennyrecords.com/v1/opportunities/notice/2abf7cc70fcf4b22a26dacece914ff14
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Federal bid digest" workflow.
- Settings: keywords (default "janitorial"), NAICS code (optional), state (optional), set-aside (optional, e.g. SBA, WOSB, SDVOSBC).
- Call search_contract_opportunities with those settings and open_only = true, posted_since = 7 days ago.
- For the five notices with the soonest deadlines, call get_contract_opportunity and write a two-sentence summary of each.
- Send the result as one email or Slack message, newest deadline first, with a link to each notice.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
```

## What the app shows

- Notice title and agency
- Set-aside and NAICS
- Response deadline
- Description summary
- Link to the notice

## Make it recurring

Schedule it weekly (n8n, Zapier, Make, a cron job or a scheduled Claude task).
