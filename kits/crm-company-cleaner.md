<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# CRM company list cleaner

A cleaned, de-duplicated company list: consistent names and legal forms, DBA names split out, likely duplicates grouped, and official IDs for the companies that have them.

For: RevOps and CRM admins, procurement teams and data engineers.

Cost of one run: 12¢; the 100 free calls a new key starts with cover 8 runs. Plus verify_business at 4¢, only when the user chooses it.

## Tools in one run

- `clean_company_names` × 2: clean and group up to 200 names (100 per call). https://pennyrecords.com/tools/clean_company_names.md
- `resolve_organization` × 10: official IDs (CIK, LEI, EIN, FDIC) for the ten biggest accounts. https://pennyrecords.com/tools/resolve_organization.md
- `verify_business` × 5 (optional): check a vendor is real and licensed before paying it. https://pennyrecords.com/tools/verify_business.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: clean_company_names, resolve_organization, verify_business. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/building-blocks/company-names?name=ACME%20WIDGETS,%20L.L.C.%20DBA%20ACME
  https://api.pennyrecords.com/v1/id-resolver/organization?name=Apple%20Inc.
  https://api.pennyrecords.com/v1/packs/verify?name=lakeway%20pool&state=TX&kind=contractor
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Company list cleaner" app.
- Input: a pasted list or CSV column of company names (up to 200).
- Call clean_company_names with names in batches of 100. Show original, name, legal form, DBA, match_key, and a "duplicate group" number from likely_duplicates.
- Let the user tick up to ten rows and call resolve_organization with each name; show linked_ids (CIK, ticker, LEI, EIN, FDIC cert).
- Rows flagged may_be_a_person: show them greyed out and never look them up.
- Add a "Download CSV" button with the cleaned columns.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "Name cleanup is text processing only. Organisations only: names that may be a person's are flagged and never looked up."
```

## What the app shows

- Original name
- Clean name
- Legal form
- DBA
- Duplicate group
- CIK, LEI or EIN where found

## Make it recurring

Run it monthly on new CRM accounts or vendor records before they are merged.

Note: Name cleanup is text processing only. Organisations only: names that may be a person's are flagged and never looked up.
