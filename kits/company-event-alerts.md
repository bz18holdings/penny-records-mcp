<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# 8-K event alerts

A daily alert listing companies that filed a chosen 8-K event, such as a cybersecurity incident, bankruptcy, auditor change or restatement, filtered by state or industry.

For: Credit analysts, vendor-risk teams, journalists and sales teams.

Cost of one run: 1.5¢; the 100 free calls a new key starts with cover 100 runs.

## Tools in one run

- `search_company_events`: companies reporting the event in the date range. https://pennyrecords.com/tools/search_company_events.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: search_company_events. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/company-events/search?event=cybersecurity_incident
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build an "8-K event alert".
- Settings: event (default cybersecurity_incident), optional state, optional SIC industry code, listed companies only (yes or no).
- Call search_company_events with event, since = yesterday, and the settings.
- If any rows come back, send one email or Slack message listing them with links. If none, send nothing.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
```

## What the app shows

- Company and ticker
- Event and filing date
- State and industry
- Filing link

## Make it recurring

Schedule it every weekday morning.
