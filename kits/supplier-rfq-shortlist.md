<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Supplier RFQ shortlist

Type what you need and where, and get a shortlist of supplier companies that make it, each already screened against sanctions, recalls, EPA, OSHA and other records, ready to send an RFQ to.

For: Procurement and purchasing teams, sourcing agents and small manufacturers.

Cost of one run: 20¢; the 100 free calls a new key starts with cover 100 runs. Plus verify_business at 4¢, only when the user chooses it. Plus estimate_landed_cost at 9¢, only when the user chooses it.

## Tools in one run

- `shortlist_suppliers`: up to 10 supplier companies, each screened. https://pennyrecords.com/tools/shortlist_suppliers.md
- `verify_business` (optional): re-check the chosen supplier right before paying it. https://pennyrecords.com/tools/verify_business.md
- `estimate_landed_cost` (optional): compare with importing the same part. https://pennyrecords.com/tools/estimate_landed_cost.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: shortlist_suppliers, verify_business, estimate_landed_cost. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/procurement/suppliers?material=aluminum%20castings&state=OH
  https://api.pennyrecords.com/v1/packs/verify?name=lakeway%20pool&state=TX&kind=contractor
  https://api.pennyrecords.com/v1/procurement/landed-cost?hts_code=8507.60.00&origin_country=CN&customs_value_usd=12000&quantity=400&freight_usd=1800&additional_duty_pct=25
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Supplier RFQ shortlist" app.
- Inputs: what we need (material or component in plain words, or a NAICS code), a US state, and an optional metro or county.
- Call shortlist_suppliers with material (or naics), state and metro/county. Show the suppliers in the order returned: company, city, industries, items_to_review, the review details, confirmed_on and the epa_report link.
- Give each row a "Copy RFQ email" button that drafts a short request for quote addressed to the company (no person's name), and a "Re-check before paying" button that calls verify_business with the company name and state.
- Optional: a "Compare with importing" panel that takes an HTS code, origin country, price and freight and calls estimate_landed_cost.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Public records about companies, not a rating or recommendation. Penny Records brokers nothing and takes no cut. Confirm capabilities and certifications with each supplier."
```

## What the app shows

- Company, city and county
- Industry (NAICS)
- Items to review and what they are
- Registers that confirm the company
- Source links

## Make it recurring

Rerun when sourcing a new part; re-check a supplier with verify_business before each payment.

Note: Public records about companies, not a rating or recommendation. Penny Records brokers nothing and takes no cut. Confirm capabilities and certifications with each supplier.
