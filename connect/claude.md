<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Add Penny Records to Claude

Who can: Claude on the web, desktop and mobile apps. On a work plan, an admin may need to allow it first.

1. Open **Settings › Connectors**, browse the directory and search for **Penny Records**.
2. Choose **Connect**. A Penny Records sign-in page opens. Paste your API key (or create a free account) and choose **Allow**. You only do this once.
3. Not in your search results? Choose **Add custom connector** instead, name it **Penny Records** (exactly that, so shared Penny Records artifacts find it) and paste `https://api.pennyrecords.com/all/mcp`.

**Using it:** Ask in plain words. Claude picks the tool.

- Claude Code: `claude mcp add --transport http penny-records https://api.pennyrecords.com/mcp`. More clients on the [setup guide](https://pennyrecords.com/docs).

## Try asking

- "Is 10 Ocean Ave, Milford CT in a flood zone?"
- "Build me a dashboard of insider trades at Meta this year."

Same guide on the site: https://pennyrecords.com/connect/claude
