<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Reference checker

Paste a bibliography and see which references are real, which are retracted and which could not be found, with a formatted citation for each one that checks out.

For: Students, editors, researchers and anyone checking AI-written drafts.

Cost of one run: 10¢; the 100 free calls a new key starts with cover 100 runs.

## Tools in one run

- `verify_bibliography`: checks up to 25 references for fakes and retractions. https://pennyrecords.com/tools/verify_bibliography.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: verify_bibliography. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/citations/bibliography?ref=<first%20reference>&ref=<second%20reference>
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build a "Reference checker".
- Input: a pasted bibliography, one reference per line.
- Split it into lines and call verify_bibliography with references = the lines (25 at a time).
- Show a table with a status badge per reference: found, not found or retracted, with the matched DOI and title.
- Add "Copy the clean bibliography" for the references that checked out.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
```

## What the app shows

- Reference as given
- Found, not found or retracted
- Matched DOI and title
- Formatted citation

## Make it recurring

No schedule: run it on each draft before it goes out.
