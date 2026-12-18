<!-- Generated from pennyrecords.com's own definitions (scripts/oss/build.ts). Live prices: pennyrecords.com/pricing -->

# Editors and coding agents

## Claude Code

```bash
claude mcp add --transport http penny-records https://api.pennyrecords.com/mcp
# or with a key instead of the one-time sign-in:
claude mcp add --transport http penny-records https://api.pennyrecords.com/mcp --header "Authorization: Bearer $PENNY_RECORDS_API_KEY"
```

## Cursor

One-click: [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=penny-records&config=eyJ1cmwiOiJodHRwczovL2FwaS5wZW5ueXJlY29yZHMuY29tL21jcCJ9). Or in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "penny-records": {
      "url": "https://api.pennyrecords.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:PENNY_RECORDS_API_KEY}"
      }
    }
  }
}
```

## VS Code (GitHub Copilot agent mode)

One-click: [Add to VS Code](vscode:mcp/install?%7B%22name%22%3A%22penny-records%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.pennyrecords.com%2Fmcp%22%7D). Or in `.vscode/mcp.json`:

```json
{
  "servers": {
    "penny-records": {
      "type": "http",
      "url": "https://api.pennyrecords.com/mcp"
    }
  }
}
```

## Windsurf

In `~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "penny-records": {
      "serverUrl": "https://api.pennyrecords.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:PENNY_RECORDS_API_KEY}"
      }
    }
  }
}
```

## OpenAI Codex CLI

In `~/.codex/config.toml`:

```toml
[mcp_servers.penny-records]
url = "https://api.pennyrecords.com/mcp"
bearer_token_env_var = "PENNY_RECORDS_API_KEY"
```

## Gemini CLI

In `~/.gemini/settings.json`:

```json
{
  "mcpServers": {
    "penny-records": {
      "httpUrl": "https://api.pennyrecords.com/mcp",
      "headers": {
        "Authorization": "Bearer $PENNY_RECORDS_API_KEY"
      }
    }
  }
}
```

## Claude Desktop, or any client that only runs local (stdio) servers

The `penny-records` package bridges a local stdio client to the hosted server:

```json
{
  "mcpServers": {
    "penny-records": {
      "command": "npx",
      "args": [
        "-y",
        "penny-records",
        "mcp"
      ],
      "env": {
        "PENNY_RECORDS_API_KEY": "pr_live_..."
      }
    }
  }
}
```

Python instead of Node: `"command": "uvx", "args": ["penny-records", "mcp"]`.
