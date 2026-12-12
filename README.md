# mcp-server-starter

A minimal [Model Context Protocol](https://modelcontextprotocol.io) server in Python, built with the official `mcp` SDK (v2). It exposes two small tools that are handy when you build RAG systems:

| Tool | What it does |
|---|---|
| `chunk_text(text, size=120, overlap=30)` | Splits text into overlapping word chunks |
| `estimate_tokens(text)` | Rough token estimate for prompt budgeting |

> Demo and learning project. It shows the shape of an MCP server in about 50 lines, so you can swap the tools for your own.

## Setup

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt        # Windows: .venv\Scripts\pip
python server.py                                  # speaks MCP over stdio
```

## Use it from Claude Desktop

Add this to `claude_desktop_config.json` (Settings → Developer → Edit Config) and restart Claude Desktop:

```json
{
  "mcpServers": {
    "rag-helper": {
      "command": "/absolute/path/to/.venv/bin/python",
      "args": ["/absolute/path/to/mcp-server-starter/server.py"]
    }
  }
}
```

On Windows use paths like `C:\path\to\.venv\Scripts\python.exe`.

Then ask something like: *"Split this policy into 80-word chunks with 20 words of overlap and tell me roughly how many tokens each one is."*

## Add your own tool

```python
@mcp.tool()
def lookup_order(order_id: str) -> dict:
    """Describe what the tool does. The model reads this docstring to decide when to call it."""
    return {"order_id": order_id, "status": "shipped"}
```

Type hints become the tool's input schema, and the docstring becomes its description, so write both for the model, not just for people.

## Tests

```bash
pip install pytest
python -m pytest -q
```

## Licence

MIT
