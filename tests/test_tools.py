import asyncio

from server import chunk_text, estimate_tokens, mcp


def test_chunk_text_overlap():
    text = " ".join(str(i) for i in range(10))
    assert chunk_text(text, size=4, overlap=2) == ["0 1 2 3", "2 3 4 5", "4 5 6 7", "6 7 8 9"]


def test_estimate_tokens():
    r = estimate_tokens("one two three four")
    assert r["characters"] == 18 and r["estimate"] >= 5


def test_tools_are_registered():
    names = {t.name for t in asyncio.run(mcp.list_tools())}
    assert {"chunk_text", "estimate_tokens"} <= names
