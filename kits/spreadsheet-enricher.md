<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Spreadsheet enricher

Upload a CSV of businesses or addresses and download it back with county, tract and metro, FEMA flood zone and risk rating, county income and unemployment, SEC and IRS identity and the industry title for every row, plus an optional sanctions screen for vendor lists.

For: Insurance brokers, sales ops, CRE and franchise teams, procurement and anyone handed a spreadsheet of businesses or sites.

Cost of one run: $2.00. Plus get_county_context_pack at 2.5¢, only when the user chooses it.

## Tools in one run

- `enrich_list` × 100: 100 rows at 2¢ a row, sent 50 rows a call (only rows where something is found are charged). https://pennyrecords.com/tools/enrich_list.md
- `get_county_context_pack` (optional): a cited profile of the county most rows fall in. https://pennyrecords.com/tools/get_county_context_pack.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: enrich_list, get_county_context_pack. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  POST https://api.pennyrecords.com/v1/enrich/list with JSON body {"rows":[{"name":"Acme Widgets LLC","address":"350 Fifth Ave, New York, NY 10118"}]}
  https://api.pennyrecords.com/v1/context-packs/county?county=Harris&state=TX
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Spreadsheet enricher" app.
- Input: a CSV upload (or pasted table) of businesses or sites, up to 500 rows. Keep the user's own columns as they are.
- Give each row an id (its row number) and send the rows to enrich_list in POST batches of 50 as csv (the header row plus 50 rows) or as rows objects with id, name, address, city, state, zip, ein, ticker, naics. Never put rows in a URL.
- Checkboxes for what to add (the add input): place, flood, hazard, area, company, industry, nonprofit are on by default; licence (Florida contractors) and sanctions (+2¢ a row) only when ticked. Show the price before running: rows × 2¢ (4¢ with sanctions).
- Join each answer row back to the user's row by id. Show a table with the user's columns first, then county, county FIPS, tract, metro, flood zone, flood risk, county risk rating, county per-capita income, unemployment, SEC ticker, NAICS title and status. Grey out rows with status nothing_found (they were not charged).
- Add a "Download CSV" button (or use format=csv and append the returned columns). Keep the file in the page only: never store or log it.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Rows are processed in flight and never stored by Penny Records. Businesses and places only: names that look like a person's are skipped. Flood zones and risk ratings are FEMA's research data, not an official determination or an underwriting decision."
```

## What the app shows

- Your columns, untouched
- County, FIPS, tract and metro
- Flood zone and flood risk
- FEMA risk rating and top hazards
- County population, income, unemployment and pay
- SEC CIK and ticker, nonprofit status, NAICS title
- Sanctions screen (if chosen)

## Make it recurring

Run it whenever a new list arrives; nothing is kept between runs.

Note: Rows are processed in flight and never stored by Penny Records. Businesses and places only: names that look like a person's are skipped. Flood zones and risk ratings are FEMA's research data, not an official determination or an underwriting decision.
