<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Salary and move calculator

A widget where someone enters a job, a salary and two places, and sees where that pay sits in the local range, the equivalent salary after a move, and the rent, power bills and jobs picture at the destination.

For: Recruiters, HR teams, relocation firms and career sites.

Cost of one run: 7¢; the 100 free calls a new key starts with cover 50 runs.

## Tools in one run

- `check_salary`: local pay range and where the salary sits. https://pennyrecords.com/tools/check_salary.md
- `get_relocation_brief`: equivalent salary, rent, power bills, jobs and storms at the destination. https://pennyrecords.com/tools/get_relocation_brief.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: check_salary, get_relocation_brief. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/salary?occupation=registered%20nurse&city=austin&state=TX&salary=90000&compare_city=denver&compare_state=CO
  https://api.pennyrecords.com/v1/packs/relocation?from=Stamford,%20CT&to=Raleigh,%20NC&salary=95000
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Salary and move calculator" widget.
- Inputs: job title, current city and state, salary, and destination city and state.
- Call check_salary with occupation, city, state, salary, compare_city and compare_state.
- Call get_relocation_brief with from = "City, ST", to = "City, ST" and salary.
- Show the pay range as a bar with the salary marked, then a side-by-side table of the two places. Keep the source links under each section.
- Call the API from your server code, so visitors never see your key.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
```

## What the app shows

- Local pay range and percentile
- Equivalent salary after the move
- Rent and power bills
- Jobs and home prices at the destination
- Source links

## Make it recurring

No schedule needed: it runs each time a visitor uses it, so it suits a page on your own site.
