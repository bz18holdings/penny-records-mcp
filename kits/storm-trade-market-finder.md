<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Storm-driven trade market finder

A ranked list of counties where storm demand is high and the trade is thin on the ground, with each county's storm record, so a business knows where to expand or advertise first.

For: Roofing, lightning protection, tree service and restoration businesses, and the people who sell to them.

Cost of one run: 15¢; the 100 free calls a new key starts with cover 25 runs.

## Tools in one run

- `screen_markets`: rank counties by supply per resident against demand. https://pennyrecords.com/tools/screen_markets.md
- `search_storm_events` × 3: storm history for the top three counties. https://pennyrecords.com/tools/search_storm_events.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: screen_markets, search_storm_events. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/markets?business=speech%20therapy&states=NC&states=SC
  https://api.pennyrecords.com/v1/weather-history/storms?state=OK&event_type=tornado
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a one-page app called "Where storms meet thin supply".
- Inputs: a trade in everyday words (default "lightning protection") and one to six US states (default FL and TX).
- Call screen_markets with business = the trade, states = the states, goal = "open". Show the ranked counties in a sortable table.
- For the top three counties, call search_storm_events with state and county, and show event counts by type and total reported damage beside each one.
- Add a "Download CSV" button for the table.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "County-level market research from public registers and NOAA storm records. It lists places, not people."
```

## What the app shows

- County and state
- Businesses per 10,000 residents
- Demand and growth signals
- Storm events and reported damage since 2010
- Source links

## Make it recurring

Run it each quarter for your states and compare the ranking with last quarter's CSV.

Note: County-level market research from public registers and NOAA storm records. It lists places, not people.
