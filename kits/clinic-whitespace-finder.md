<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Clinic and practice whitespace finder

A map-ready table of the counties with the fewest providers of a specialty per resident, joined with demand signals and local demographics, to shortlist where a new practice is most needed.

For: Therapy, dental and specialty practice owners, healthcare consultants and roll-ups.

Cost of one run: 17¢; the 100 free calls a new key starts with cover 20 runs.

## Tools in one run

- `count_providers_by_area`: providers of the specialty per 10,000 residents, by county. https://pennyrecords.com/tools/count_providers_by_area.md
- `screen_markets`: supply versus demand and growth by county. https://pennyrecords.com/tools/screen_markets.md
- `get_demographics` × 3: population, income and age for the top three. https://pennyrecords.com/tools/get_demographics.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: count_providers_by_area, screen_markets, get_demographics. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/npi-counts/counts?specialty=speech%20therapy&state=NC
  https://api.pennyrecords.com/v1/packs/markets?business=speech%20therapy&states=NC&states=SC
  https://api.pennyrecords.com/v1/demographics/profile?place=Stamford&state=CT
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Where is this specialty missing?" app.
- Inputs: a specialty in everyday words (default "speech therapy") and a state (default NC).
- Call count_providers_by_area with specialty and state, sort = "fewest". Call screen_markets with business = the specialty, states = [state], goal = "open".
- Join the two on county name and show one table: providers per 10,000 residents, then the demand and growth columns from screen_markets.
- For the three thinnest counties with at least 20,000 people, call get_demographics and add population and median household income.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Counts come from the public NPI registry by county. The app shows aggregates, not individual providers."
```

## What the app shows

- County
- Providers per 10,000 residents
- Demand and growth signals
- Population and median income
- Source links

## Make it recurring

Re-run monthly: the provider registry updates weekly, so new entrants show up quickly.

Note: Counts come from the public NPI registry by county. The app shows aggregates, not individual providers.
