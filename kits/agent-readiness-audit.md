<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Agent-readiness audit for client sites

Run the free agent visibility check across your clients' sites, see which ones AI agents can read, book or order from, and buy the ready-to-paste fix kit only for the ones that need it.

For: Web agencies, freelancers and local marketing consultants.

Cost of one run: free; the 100 free calls a new key starts with cover unlimited runs. Plus build_agent_fix_kit at $9.00, only when the user chooses it. Plus build_product_feed at $5.00, only when the user chooses it. Plus create_watch at 1¢, only when the user chooses it.

## Tools in one run

- `check_agent_visibility`: free check of what agents see about a business. https://pennyrecords.com/tools/check_agent_visibility.md
- `build_agent_fix_kit` (optional): ready-to-paste schema.org, llms.txt and robots.txt files. https://pennyrecords.com/tools/build_agent_fix_kit.md
- `build_product_feed` (optional): OpenAI and Google shopping feeds for clients that sell products. https://pennyrecords.com/tools/build_product_feed.md
- `create_watch` (optional): weekly readiness watch per client site (check_agent_readiness, 2¢ a check). https://pennyrecords.com/tools/create_watch.md

## Build prompt

```text
I'm building a small app on Penny Records (business, industry and public records for AI agents; every answer cites its source).

Data access, use whichever fits where this app runs:
- MCP: connect https://api.pennyrecords.com/mcp and sign in with my Penny Records API key. Tools this app uses: check_agent_visibility, build_agent_fix_kit, build_product_feed, create_watch. If one isn't listed directly, call it through call_tool with its name and arguments.
- REST (web apps, no-code tools, scripts): GET requests from server-side code only, with the header "Authorization: Bearer <key from the PENNY_KEY secret>". Never put the key in browser code. Example calls:
  https://api.pennyrecords.com/v1/packs/agent-visibility?name=patagonia&website=patagonia.com
  https://api.pennyrecords.com/v1/packs/agent-fix-kit?name=patagonia&website=patagonia.com
  https://api.pennyrecords.com/v1/packs/product-feed?website=examplestore.com
  https://api.pennyrecords.com/v1/watches/create?dataset=recalls&tool=search_recalls&arguments={"query":"peanut%20butter"}&frequency=daily
- Each tool's inputs and outputs: https://pennyrecords.com/tools/<tool name>.md
- While building (free, no data charges): get_sample_data with a tool's name gives real, dated example rows to build the screens and types on (they are a labelled sample, so switch to live calls before launch); preflight_calls checks the planned calls and their arguments before anything runs; estimate_cost prices a month of use.

Build an "Agent-readiness audit" for a list of client businesses.
- Input: a list of rows with business name, website and optional state.
- For each row, call check_agent_visibility with name, website and state. Show a pass/fail grid per check.
- Next to each failing client, add a "Build fix kit" button that calls build_agent_fix_kit with the business details only after the user confirms the price, then shows the files to paste in.
- For clients that sell products online, add a "Build shopping feeds" button that calls build_product_feed with the website after the user confirms the $5 price, and offers the openai_product_feed_jsonl and google_merchant_tsv as downloads, with the per-product missing fields.
- Add a "Watch this site" toggle that calls create_watch with dataset "packs", tool "check_agent_readiness", arguments {"website": ...} and frequency "weekly", so the agency hears when a client's readiness changes.

Always:
- Show the source links each answer returns ("sources") next to the figures they support, and the date the data was fetched.
- If an answer comes back empty, say so plainly and show its next_steps, rather than guessing.
- Keep calls to the ones listed above for each run (each call has a small per-call price).
- Keep this note visible in the app: "The check is free. Only the fix kit is charged, and only when someone chooses to build one."
```

## What the app shows

- Client and website
- Checks passed and failed
- What agents see from public records
- Fix kit files when bought

## Make it recurring

Re-check every client site monthly; sites drift when themes or plugins change.

Note: The check is free. Only the fix kit is charged, and only when someone chooses to build one.
