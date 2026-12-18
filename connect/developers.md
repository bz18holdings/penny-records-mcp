<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Developer platforms

Every example uses the remote MCP server with your key as a bearer token. Keep the key server-side.

## OpenAI Responses API

Remote MCP tool. Works with any model that supports tools.

```python
from openai import OpenAI
client = OpenAI()
resp = client.responses.create(
    model=MODEL,  # any current OpenAI model with tool use
    tools=[{
        "type": "mcp",
        "server_label": "penny_records",
        "server_url": "https://api.pennyrecords.com/mcp",
        "headers": {"Authorization": "Bearer " + PENNY_RECORDS_KEY},
        "require_approval": "never",
    }],
    input="Is 10 Ocean Ave, Milford CT in a flood zone?",
)
print(resp.output_text)
```

## OpenAI Agents SDK

Streamable HTTP server; the agent lists and calls our tools itself.

```python
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

async with MCPServerStreamableHttp(
    name="Penny Records",
    params={"url": "https://api.pennyrecords.com/mcp", "headers": {"Authorization": f"Bearer {PENNY_RECORDS_KEY}"}},
) as penny:
    agent = Agent(name="Researcher", mcp_servers=[penny])
    result = await Runner.run(agent, "Which funds hold the most Nvidia?")
```

## xAI API (Grok)

xAI's remote MCP tool: our address, a short label, and your key as the bearer token.

```python
from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import mcp

client = Client()
chat = client.chat.create(
    model=MODEL,  # any current Grok model
    tools=[mcp(server_url="https://api.pennyrecords.com/mcp", server_label="penny_records",
               authorization=PENNY_RECORDS_KEY)],
)
chat.append(user("Are insiders selling Tesla stock this quarter?"))
print(chat.sample().content)
```

## Gemini CLI

In ~/.gemini/settings.json. Leave out headers and run /mcp auth penny-records to sign in with OAuth instead.

```json
{
  "mcpServers": {
    "penny-records": {
      "httpUrl": "https://api.pennyrecords.com/mcp",
      "headers": { "Authorization": "Bearer $PENNY_RECORDS_KEY" }
    }
  }
}
```

## Gemini API (Python)

The google-genai SDK calls tools from an MCP session for you.

```python
from google import genai
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

client = genai.Client()
headers = {"Authorization": f"Bearer {PENNY_RECORDS_KEY}"}
async with streamablehttp_client("https://api.pennyrecords.com/mcp", headers=headers) as (r, w, _):
    async with ClientSession(r, w) as session:
        await session.initialize()
        resp = await client.aio.models.generate_content(
            model=MODEL,  # any current Gemini model
            contents="What were Apple's last four years of revenue?",
            config=genai.types.GenerateContentConfig(tools=[session]),
        )
        print(resp.text)
```

## Claude API

The MCP connector: Claude calls our tools during the request.

```python
import anthropic
client = anthropic.Anthropic()
msg = client.beta.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    mcp_servers=[{"type": "url", "url": "https://api.pennyrecords.com/mcp", "name": "penny-records",
                  "authorization_token": PENNY_RECORDS_KEY}],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "penny-records"}],
    messages=[{"role": "user", "content": "Is 10 Ocean Ave, Milford CT in a flood zone?"}],
    betas=["mcp-client-2025-11-20"],
)
```
