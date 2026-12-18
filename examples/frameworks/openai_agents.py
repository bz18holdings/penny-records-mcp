# Penny Records in the OpenAI Agents SDK, over MCP.
import asyncio, os
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

async def main():
    async with MCPServerStreamableHttp(
        name="Penny Records",
        params={"url": "https://api.pennyrecords.com/mcp", "headers": {"Authorization": f"Bearer {os.environ['PENNY_RECORDS_API_KEY']}"}},
        cache_tools_list=True,
    ) as penny:
        agent = Agent(
            name="Public records analyst",
            instructions="Use Penny Records tools for public records. Clean inputs first; cite each answer's sources.",
            mcp_servers=[penny],
        )
        result = await Runner.run(agent, "Clean the address 901 bagby st houston tx 77002, find its county, then load the county context pack and summarize the local economy in five cited bullet points. Also give the NAICS code for a coffee shop.")
        print(result.final_output)

asyncio.run(main())
