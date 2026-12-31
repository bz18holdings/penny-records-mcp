<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Address list enricher

Paste or upload a list of addresses and get it back standardized, geocoded and tagged with county, tract and metro, plus a one-paragraph cited profile of each county in the list.

For: Sales ops, field teams, franchise developers and anyone with a spreadsheet of business or site addresses.

Cost of one run: 11.5¢; the 100 free calls a new key starts with cover 14 runs. Plus zip_to_county at 1¢, only when the user chooses it.

## Tools in one run

- `clean_address` × 4: standardize and geocode 25 addresses per call (100 addresses). https://pennyrecords.com/tools/clean_address.md
- `get_county_context_pack` × 3: a cited county profile for the three most common counties. https://pennyrecords.com/tools/get_county_context_pack.md
- `zip_to_county` (optional): county for any PO-box or unmatched address, from its ZIP. https://pennyrecords.com/tools/zip_to_county.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: clean_address, get_county_context_pack, zip_to_county. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/building-blocks/address?address=350%20fifth%20avenue%20new%20york%20ny%2010118
  https://api.pennyrecords.com/v1/context-packs/county?county=Harris&state=TX
  https://api.pennyrecords.com/v1/building-blocks/zip?zip=06820
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build an "Address list enricher" app.
- Input: a pasted list or CSV upload of US addresses (one per line, up to 100).
- Send them to clean_address in batches of 25 (addresses = the batch). Show a table: original, standardized address, status, lat, lon, county, county FIPS, tract, metro.
- For rows with status po_box or no_match that have a ZIP, call zip_to_county with those ZIPs and fill the county from it, marked "from ZIP".
- Count rows by county FIPS. For the three most common counties, call get_county_context_pack with fips and show five of its passages with their cite lines.
- Add a "Download CSV" button. Never store the addresses: keep them in the page only.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Addresses are geocoded in flight by the Census geocoder and never stored. Use it for business and site addresses; do not build it around looking up people."
```

## What the app shows

- Standardized address
- Latitude and longitude
- County and FIPS
- Census tract
- Metro area
- County profile with sources

## Make it recurring

Run it whenever a new list arrives; nothing is kept between runs.

Note: Addresses are geocoded in flight by the Census geocoder and never stored. Use it for business and site addresses; do not build it around looking up people.
