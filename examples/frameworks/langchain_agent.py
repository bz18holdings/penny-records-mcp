# Penny Records in a LangChain agent, over MCP.
import asyncio, os
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

async def main():
    client = MultiServerMCPClient({
        "penny_records": {
            "transport": "streamable_http",
            "url": "https://api.pennyrecords.com/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['PENNY_RECORDS_API_KEY']}"},
        }
    })
    tools = await client.get_tools()
    agent = create_agent("anthropic:claude-sonnet-5-5", tools)
    result = await agent.ainvoke({"messages": [{"role": "user", "content": "Clean the address 901 bagby st houston tx 77002, find its county, then load the county context pack and summarize the local economy in five cited bullet points. Also give the NAICS code for a coffee shop."}]})
    print(result["messages"][-1].content)

asyncio.run(main())
