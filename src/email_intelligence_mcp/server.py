from __future__ import annotations

from fastmcp import FastMCP

from .service import (
    classify_synthetic_message as _classify_synthetic_message,
    get_message as _get_message,
    inventory_messages as _inventory_messages,
    list_mailboxes as _list_mailboxes,
    search_messages as _search_messages,
)


mcp = FastMCP(name="Email Intelligence MCP — Synthetic Demo")


@mcp.tool
def list_mailboxes() -> list[dict[str, object]]:
    """List the mailbox names available in the synthetic provider."""
    return _list_mailboxes()


@mcp.tool
def inventory_messages(mailbox: str = "demo-inbox", limit: int = 20) -> list[dict[str, object]]:
    """Return bounded message metadata; message bodies are omitted."""
    return _inventory_messages(mailbox=mailbox, limit=limit)


@mcp.tool
def search_messages(query: str, mailbox: str = "demo-inbox", limit: int = 10) -> list[dict[str, object]]:
    """Search the synthetic mailbox and return matching metadata."""
    return _search_messages(query=query, mailbox=mailbox, limit=limit)


@mcp.tool
def get_message(message_id: str, mailbox: str = "demo-inbox") -> dict[str, object] | None:
    """Retrieve one synthetic message by its exact demo identifier."""
    return _get_message(message_id=message_id, mailbox=mailbox)


@mcp.tool
def classify_message(message_id: str, mailbox: str = "demo-inbox") -> dict[str, str] | None:
    """Classify one synthetic message using transparent keyword rules."""
    return _classify_synthetic_message(message_id=message_id, mailbox=mailbox)


def main() -> None:
    # STDIO keeps this demo local and avoids opening a network listener.
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
