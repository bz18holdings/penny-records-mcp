<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Contractor and mover check form

A form where someone enters a Florida contractor's name or a mover's USDOT number and gets back licence status, authority, insurance on file and a sanctions screen, plus a dated receipt of what was checked.

For: Property managers, procurement teams and no-code builders using a form tool.

Cost of one run: 8¢; the 100 free calls a new key starts with cover 33 runs.

## Tools in one run

- `vet_contractor`: Florida contractor licence status plus sanctions screen. https://pennyrecords.com/tools/vet_contractor.md
- `check_carrier`: USDOT status, authority and insurance on file (movers and trucking). https://pennyrecords.com/tools/check_carrier.md
- `create_audit_receipt`: dated, hashed record of what the check returned. https://pennyrecords.com/tools/create_audit_receipt.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: vet_contractor, check_carrier, create_audit_receipt. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/contractor?state=FL&business_name=lakeway%20pool
  https://api.pennyrecords.com/v1/carriers/check?usdot=1
  https://api.pennyrecords.com/v1/receipts/create?dataset=charities&tool=check_charity&arguments={"ein":"53-0196605"}
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Check a contractor or mover" form.
- Fields: a Florida contractor's business name, and an optional USDOT number.
- If a USDOT number is given, call check_carrier with usdot. Otherwise call vet_contractor with state = "FL" and business_name.
- Then call create_audit_receipt with the dataset, tool and arguments of the check, and show its link so the result can be filed.
- Show a green, amber or red status line from the licence or authority status, with the source links underneath.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "For checking businesses before you hire or pay them. Not a consumer report."
```

## What the app shows

- Licence status and expiry
- USDOT authority and insurance on file
- Sanctions matches to review
- Receipt link

## Make it recurring

Re-check every vendor on your approved list each month and flag any status change.

Note: For checking businesses before you hire or pay them. Not a consumer report.
