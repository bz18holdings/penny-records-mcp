// Penny Records in the Vercel AI SDK, over MCP. Server-side only: the key must not reach the browser.
import { createMCPClient } from "@ai-sdk/mcp";
import { anthropic } from "@ai-sdk/anthropic";
import { generateText, isStepCount } from "ai";

const mcp = await createMCPClient({
  transport: {
    type: "http",
    url: "https://api.pennyrecords.com/mcp",
    headers: { Authorization: `Bearer ${process.env.PENNY_RECORDS_API_KEY}` },
  },
});
try {
  const { text } = await generateText({
    model: anthropic("claude-sonnet-5-5"),
    tools: await mcp.tools(),
    stopWhen: isStepCount(10),
    prompt: "Clean the address 901 bagby st houston tx 77002, find its county, then load the county context pack and summarize the local economy in five cited bullet points. Also give the NAICS code for a coffee shop.",
  });
  console.log(text);
} finally {
  await mcp.close();
}
