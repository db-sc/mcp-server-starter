"""A minimal MCP server with two small, useful tools for people building RAG systems.

Run it over stdio (what Claude Desktop and most MCP clients expect):

    python server.py
"""

import math
import re

from mcp.server import MCPServer

mcp = MCPServer(
    name="rag-helper",
    instructions="Small helpers for preparing text for retrieval: split text into chunks and estimate token counts.",
)


@mcp.tool()
def chunk_text(text: str, size: int = 120, overlap: int = 30) -> list[str]:
    """Split text into overlapping chunks of `size` words, with `overlap` words shared between neighbours."""
    if size <= 0:
        raise ValueError("size must be positive")
    if not 0 <= overlap < size:
        raise ValueError("overlap must be >= 0 and smaller than size")
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, max(len(words) - overlap, 1), step) if words[i:i + size]]


@mcp.tool()
def estimate_tokens(text: str) -> dict:
    """Rough token estimate for English text (about 4 characters or 0.75 words per token).

    Good enough for budgeting a prompt. Use the model provider's tokenizer when you need an exact number.
    """
    by_chars = math.ceil(len(text) / 4)
    by_words = math.ceil(len(re.findall(r"\S+", text)) / 0.75)
    return {"characters": len(text), "estimate": max(by_chars, by_words), "by_chars": by_chars, "by_words": by_words}


if __name__ == "__main__":
    mcp.run()
