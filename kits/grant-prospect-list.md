<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Grant prospect list

A ranked list of foundations that fund a cause in a place, with how much they give, whether they accept applications, and their giving trend, plus local figures for the needs statement.

For: Nonprofit development staff, grant writers and fundraising consultants.

Cost of one run: 24.5¢; the 100 free calls a new key starts with cover 20 runs.

## Tools in one run

- `find_grant_funding`: top foundations for the cause and place. https://pennyrecords.com/tools/find_grant_funding.md
- `get_foundation` × 3: how to apply and recent grants for the top three. https://pennyrecords.com/tools/get_foundation.md
- `get_demographics`: local figures for the needs statement. https://pennyrecords.com/tools/get_demographics.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: find_grant_funding, get_foundation, get_demographics. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/grant-funding?cause=youth%20soccer&state=CT
  https://api.pennyrecords.com/v1/foundation-grants/foundation?name=william%20penn%20foundation
  https://api.pennyrecords.com/v1/demographics/profile?place=Stamford&state=CT
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Grant prospect list" app.
- Inputs: the cause in plain words (default "youth soccer"), state, and optional city.
- Call find_grant_funding with cause, state and city. Show the foundations in a table.
- For the top three, call get_foundation with name (and recipient_state = the state) and add how to apply and their most relevant recent grants.
- Call get_demographics for the city (or state) and add a short "local need" box with the figures and their sources.
- Add "Copy as CSV" and "Copy needs-statement figures" buttons.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
```

## What the app shows

- Foundation
- Matching giving and typical grant
- Open to applications
- Payout and renewal pattern
- Local population and income
- Source links

## Make it recurring

Refresh it each quarter as new 990-PF filings arrive.
