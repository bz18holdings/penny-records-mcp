# Penny Records in a CrewAI crew, over MCP.
import os
from crewai import Agent, Crew, Task
from crewai.mcp import MCPServerHTTP

penny = MCPServerHTTP(
    url="https://api.pennyrecords.com/mcp",
    headers={"Authorization": f"Bearer {os.environ['PENNY_RECORDS_API_KEY']}"},
)
analyst = Agent(
    role="Local market analyst",
    goal="Answer questions about places and companies with cited public records",
    backstory="You clean inputs with Penny Records building blocks before looking anything up.",
    mcps=[penny],
)
task = Task(description="Clean the address 901 bagby st houston tx 77002, find its county, then load the county context pack and summarize the local economy in five cited bullet points. Also give the NAICS code for a coffee shop.", expected_output="Five cited bullet points and a NAICS code", agent=analyst)
print(Crew(agents=[analyst], tasks=[task]).kickoff())
