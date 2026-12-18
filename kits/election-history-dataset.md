<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Election history research dataset

A clean, model-ready table of past results for an office and state, with FIPS codes, margins, turnout and swing, plus a profile of any county joined with income, jobs and home prices.

For: Political scientists, data journalists, students and forecasting-model researchers.

Cost of one run: 7¢; the 100 free calls a new key starts with cover 33 runs.

## Tools in one run

- `export_election_results` × 2: model-ready rows with FIPS codes, paged. https://pennyrecords.com/tools/export_election_results.md
- `get_election_area_profile`: voting history and lean, joined with economic figures. https://pennyrecords.com/tools/get_election_area_profile.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: export_election_results, get_election_area_profile. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/elections/export?office=president&level=county&state=PA&year_from=2000
  https://api.pennyrecords.com/v1/packs/election-area?county=maricopa&state=AZ
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build an "Election history dataset" notebook or app.
- Inputs: office (default president), state (default PA), first and last year.
- Call export_election_results with office, level = "county", state, year_from and year_to. Keep calling with page = 2, 3 and so on until a page comes back short, and stack the rows.
- Let the user choose a county and call get_election_area_profile with county and state to show its history and economic figures.
- Add "Download CSV" and "Download Parquet" buttons and a data dictionary built from the column names.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Historical research data. Penny Records makes no predictions or recommendations, and nothing here is betting advice."
```

## What the app shows

- Year, office, county and FIPS
- Votes, shares, margin and turnout
- Swing versus the prior election
- County income, jobs and home prices
- Source links

## Make it recurring

Refresh after each certified election.

Note: Historical research data. Penny Records makes no predictions or recommendations, and nothing here is betting advice.
