# Penny Records in a LlamaIndex agent, over MCP.
import asyncio, os
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.anthropic import Anthropic

async def main():
    client = BasicMCPClient("https://api.pennyrecords.com/mcp", headers={"Authorization": f"Bearer {os.environ['PENNY_RECORDS_API_KEY']}"})
    tools = await McpToolSpec(client=client).to_tool_list_async()
    agent = FunctionAgent(tools=tools, llm=Anthropic(model="claude-sonnet-5-5"),
                          system_prompt="Use Penny Records tools for public records. Cite each answer's sources.")
    print(await agent.run("Clean the address 901 bagby st houston tx 77002, find its county, then load the county context pack and summarize the local economy in five cited bullet points. Also give the NAICS code for a coffee shop."))

asyncio.run(main())
