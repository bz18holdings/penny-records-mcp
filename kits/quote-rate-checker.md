<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Services quote rate checker

Paste the labor categories and hourly rates from a services quote and see where each sits among GSA schedule ceiling rates for the same kind of work.

For: Finance and procurement teams, founders hiring consultants, and firms pricing government bids.

Cost of one run: 15¢; the 100 free calls a new key starts with cover 20 runs.

## Tools in one run

- `get_labor_rate_benchmarks` × 5: benchmarks for five quoted labor categories. https://pennyrecords.com/tools/get_labor_rate_benchmarks.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: get_labor_rate_benchmarks. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/procurement/labor-rates?labor_category=project%20manager&proposed_rate=165
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Quote rate checker" app.
- Input: a table of labor categories and hourly rates from a quote (up to five rows).
- For each row call get_labor_rate_benchmarks with labor_category and proposed_rate. Show the median, p25 to p75, your_quote.above_pct_of_ceiling_rates and matched_categories.
- Colour rows above the 75th percentile amber, and say why in one line using the answer's reading.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "GSA ceiling rates are maximum hourly prices on federal contracts, not wages or prices paid; commercial rates can differ."
```

## What the app shows

- Labor category as quoted
- Quoted rate
- GSA median and middle half
- Share of ceiling rates below the quote
- Example awarded rates

## Make it recurring

Run it whenever a new services quote arrives.

Note: GSA ceiling rates are maximum hourly prices on federal contracts, not wages or prices paid; commercial rates can differ.
