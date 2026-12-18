<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Add Penny Records to Claude

Who can: Claude on the web, desktop and mobile apps. Plans differ in how many custom connectors you can add.

1. Open **Settings › Connectors** and choose **Add custom connector**.
2. Name it **Penny Records** (exactly that, so shared Penny Records artifacts find it) and paste `https://api.pennyrecords.com/all/mcp`, which gives Claude every tool.
3. Choose **Connect**. A Penny Records sign-in page opens. Paste your API key (or create a free account) and choose **Allow**. You only do this once.

**Using it:** Ask in plain words. Claude picks the tool.

- Claude Code: `claude mcp add --transport http penny-records https://api.pennyrecords.com/mcp`. More clients on the [setup guide](https://pennyrecords.com/docs).

## Try asking

- "Is 10 Ocean Ave, Milford CT in a flood zone?"
- "Build me a dashboard of insider trades at Meta this year."

Same guide on the site: https://pennyrecords.com/connect/claude
