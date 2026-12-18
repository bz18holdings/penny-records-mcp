<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Property risk one-pager

Type an address, get a printable one-page summary: flood zone, FEMA hazard ratings, wildfire exposure, flood claims history nearby, EPA sites and area figures, each with its source.

For: Insurance brokers, real estate agents, lenders and property managers.

Cost of one run: 14¢; the 100 free calls a new key starts with cover 20 runs.

## Tools in one run

- `get_location_risk_report`: flood zone versus logged floods, storm history, heat and rain trends. https://pennyrecords.com/tools/get_location_risk_report.md
- `get_hazard_risk_index`: FEMA risk ratings and expected annual loss. https://pennyrecords.com/tools/get_hazard_risk_index.md
- `get_wildfire_risk`: burn probability and exposure. https://pennyrecords.com/tools/get_wildfire_risk.md
- `get_flood_claims_history`: flood claims and dollars paid in the area. https://pennyrecords.com/tools/get_flood_claims_history.md
- `get_address_report`: EPA sites, area stats and power supplier. https://pennyrecords.com/tools/get_address_report.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: get_location_risk_report, get_hazard_risk_index, get_wildfire_risk, get_flood_claims_history, get_address_report. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/location-risk?address=901%20Bagby%20St,%20Houston,%20TX%2077002
  https://api.pennyrecords.com/v1/hazard-risk/index?county=Harris&state=TX
  https://api.pennyrecords.com/v1/hazard-risk/wildfire?lat=34.10&lon=-118.68
  https://api.pennyrecords.com/v1/flood-claims/history?zip=08008
  https://api.pennyrecords.com/v1/packs/address?address=888%20Washington%20Blvd,%20Stamford,%20CT%2006901
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Property risk one-pager" app.
- Input: one US street address.
- Call get_location_risk_report, get_hazard_risk_index, get_wildfire_risk and get_flood_claims_history with that address, and get_address_report with it too. Run them in parallel.
- Lay the answers out as one printable page with a section per topic and a short plain-English headline for each.
- Keep the line "Public records summary, not an underwriting decision or a rating" at the top.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "A summary of public hazard records. It is not an underwriting decision, a rating or an inspection."
```

## What the app shows

- Flood zone and floodplain flag
- FEMA hazard ratings
- Wildfire exposure
- Flood claims in the area
- Nearby EPA sites
- Source links and date

## Make it recurring

Run it for every new listing, renewal or file as it comes in (for example from a form or a CRM trigger).

Note: A summary of public hazard records. It is not an underwriting decision, a rating or an inspection.
