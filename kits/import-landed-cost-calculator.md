<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Import landed cost calculator

Describe a product, choose its tariff code, and see what a shipment really costs delivered: duty, customs fees, freight and any extra duty, per shipment and per unit.

For: Ecommerce sellers, small importers and purchasing teams.

Cost of one run: 10¢; the 100 free calls a new key starts with cover 50 runs.

## Tools in one run

- `search_tariff_codes`: candidate HTS codes from product words. https://pennyrecords.com/tools/search_tariff_codes.md
- `estimate_landed_cost`: duty, MPF and HMF fees, freight and extra duty. https://pennyrecords.com/tools/estimate_landed_cost.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: search_tariff_codes, estimate_landed_cost. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/tariffs/search?q=lithium-ion%20batteries
  https://api.pennyrecords.com/v1/procurement/landed-cost?hts_code=8507.60.00&origin_country=CN&customs_value_usd=12000&quantity=400&freight_usd=1800&additional_duty_pct=25
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build an "Import landed cost calculator" app.
- Step 1: the user describes the product; call search_tariff_codes with query and show the candidate lines (code, description, general rate) to choose from.
- Step 2: inputs for the chosen code: origin country, goods value in USD, quantity, weight in kg, freight, insurance, other costs, shipping mode, and an "extra duty for this origin (%)" field with a note that Section 301 and other measures change often.
- Call estimate_landed_cost and show the breakdown as a table, the cost per unit, if_it_qualifies (free-trade saving) and add_for_a_fuller_estimate.
- Keep the not_customs_advice text visible under the result.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "An estimate from public rate tables and the figures entered, not a binding classification or customs advice. A licensed customs broker can confirm."
```

## What the app shows

- HTS code and description
- Rate used and any free-trade saving
- Duty, fees, freight and total
- Cost per unit
- Duties and fees as a share of value

## Make it recurring

Rerun when prices, freight or duty rates change.

Note: An estimate from public rate tables and the figures entered, not a binding classification or customs advice. A licensed customs broker can confirm.
