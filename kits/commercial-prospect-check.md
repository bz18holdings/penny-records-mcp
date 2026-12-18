<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Commercial prospect check

Paste a list of company names and get one row each: sanctions screen, identity, SEC status, recalls, licence, OSHA inspections, EPA cases and consumer complaints.

For: Commercial insurance brokers, B2B sales teams and vendor managers.

Cost of one run: 14¢; the 100 free calls a new key starts with cover 25 runs.

## Tools in one run

- `vet_business`: sanctions, identity, SEC status, private raises, recalls, licence. https://pennyrecords.com/tools/vet_business.md
- `search_osha_inspections`: inspections, citations and penalties. https://pennyrecords.com/tools/search_osha_inspections.md
- `search_epa_cases`: EPA enforcement cases. https://pennyrecords.com/tools/search_epa_cases.md
- `get_consumer_complaints`: CFPB complaints, for financial companies. https://pennyrecords.com/tools/get_consumer_complaints.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: vet_business, search_osha_inspections, search_epa_cases, get_consumer_complaints. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/business?name=medtronic
  https://api.pennyrecords.com/v1/osha/inspections?name=Acme%20Roofing&state=TX
  https://api.pennyrecords.com/v1/company-records/epa-cases?company=tyson%20foods
  https://api.pennyrecords.com/v1/consumer-complaints/company?company=wells%20fargo
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Prospect check" app.
- Input: a list of company names, one per line, each optionally followed by a comma and a two-letter state.
- For each company, call vet_business (name, state), search_osha_inspections (name, state) and search_epa_cases (company, state). Call get_consumer_complaints only for banks, lenders, card issuers and other consumer-finance companies.
- Show one row per company with counts and the most recent item in each column; a row opens to the full answers.
- Label sanctions results "possible matches for a person to review".

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Records about organisations only. Screening returns possible matches for a person to review, not a legal determination; not a consumer report and not for employment, credit or insurance eligibility decisions about individuals."
```

## What the app shows

- Company
- Sanctions matches to review
- OSHA inspections and penalties
- EPA cases
- Consumer complaints
- Source links

## Make it recurring

Run it on new leads every Monday, or on each new record your CRM creates.

Note: Records about organisations only. Screening returns possible matches for a person to review, not a legal determination; not a consumer report and not for employment, credit or insurance eligibility decisions about individuals.
