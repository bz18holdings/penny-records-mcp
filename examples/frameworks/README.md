# Penny Records in agent frameworks

Copy-paste examples that connect an agent framework to Penny Records over MCP (https://api.pennyrecords.com/mcp). Each one runs the same task:

> Clean the address 901 bagby st houston tx 77002, find its county, then load the county context pack and summarize the local economy in five cited bullet points. Also give the NAICS code for a coffee shop.

so the agent cleans the address (`clean_address`), loads the county context pack (`get_county_context_pack`) and finds the industry code (`lookup_industry_code`).

Set your key first (how to get one: https://pennyrecords.com/docs):

```bash
export PENNY_RECORDS_API_KEY=pr_live_...
```

| Framework | Language | File | Install |
| --- | --- | --- | --- |
| [LangChain / LangGraph](https://docs.langchain.com/oss/python/langchain/mcp) | Python | [langchain_agent.py](langchain_agent.py) | `pip install langchain langchain-mcp-adapters langchain-anthropic` |
| [LlamaIndex](https://developers.llamaindex.ai/python/framework/module_guides/mcp/llamaindex_mcp/) | Python | [llamaindex_agent.py](llamaindex_agent.py) | `pip install llama-index llama-index-tools-mcp llama-index-llms-anthropic` |
| [CrewAI](https://docs.crewai.com/en/mcp/overview) | Python | [crewai_agent.py](crewai_agent.py) | `pip install crewai` |
| [Vercel AI SDK](https://ai-sdk.dev/docs/ai-sdk-core/mcp-tools) | TypeScript | [vercel-ai-sdk.ts](vercel-ai-sdk.ts) | `npm i ai @ai-sdk/mcp @ai-sdk/anthropic` |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/mcp/) | Python | [openai_agents.py](openai_agents.py) | `pip install openai-agents` |

Fewer tools in context: connect to one dataset instead, for example `https://api.pennyrecords.com/building-blocks/mcp` or `/context-packs/mcp`, or to `/lite/mcp` (find_tool, get_tool_schema and call_tool reach every tool). Prices are per call and shown on every tool; failed calls are free. Docs: https://pennyrecords.com/frameworks
