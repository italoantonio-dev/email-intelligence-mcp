from __future__ import annotations

from email_intelligence_mcp.provider import SyntheticMailboxProvider


_provider = SyntheticMailboxProvider()
_CATEGORIES = ("finance", "scheduling", "operations")
_RULES = {
    "finance": ("invoice", "payment", "billing", "receipt"),
    "scheduling": ("meeting", "schedule", "calendar", "sync"),
}


def classify_message(subject: str, body: str) -> dict[str, str]:
    """Apply transparent keyword rules; this is not an LLM classification."""
    text = f"{subject}\n{body}".casefold()
    for category, keywords in _RULES.items():
        if any(keyword in text for keyword in keywords):
            return {"category": category, "method": "keyword_rules"}
    return {"category": "operations", "method": "keyword_rules"}


def list_mailboxes() -> list[dict[str, object]]:
    return [
        {"mailbox": name, "synthetic": True, "message_count": len(_provider.fetch_messages(name))}
        for name in _provider.mailbox_names()
    ]


def inventory_messages(mailbox: str = "demo-inbox", limit: int = 20) -> list[dict[str, object]]:
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 50:
        raise ValueError("limit must be an integer between 1 and 50")
    messages = _provider.fetch_messages(mailbox)
    rows = []
    for message in messages[:limit]:
        rows.append({
            "message_id": message.message_id,
            "mailbox": message.mailbox,
            "sender": message.sender,
            "subject": message.subject,
            "received_at": message.received_at,
            **classify_message(message.subject, message.body),
            "synthetic": message.synthetic,
        })
    return rows


def search_messages(query: str, mailbox: str = "demo-inbox", limit: int = 10) -> list[dict[str, object]]:
    if not isinstance(query, str) or not query.strip() or len(query) > 160:
        raise ValueError("query must contain 1 to 160 characters")
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 50:
        raise ValueError("limit must be an integer between 1 and 50")
    needle = query.casefold().strip()
    matches = [
        message for message in _provider.fetch_messages(mailbox)
        if needle in f"{message.sender}\n{message.subject}\n{message.body}".casefold()
    ][:limit]
    return [
        {
            "message_id": message.message_id,
            "mailbox": message.mailbox,
            "sender": message.sender,
            "subject": message.subject,
            "received_at": message.received_at,
            **classify_message(message.subject, message.body),
            "synthetic": message.synthetic,
        }
        for message in matches
    ]


def get_message(message_id: str, mailbox: str = "demo-inbox") -> dict[str, object] | None:
    if not isinstance(message_id, str) or not message_id.startswith("DEMO-MSG-"):
        return None
    for message in _provider.fetch_messages(mailbox):
        if message.message_id == message_id:
            return {
                "message_id": message.message_id,
                "mailbox": message.mailbox,
                "sender": message.sender,
                "subject": message.subject,
                "received_at": message.received_at,
                "body": message.body,
                **classify_message(message.subject, message.body),
                "synthetic": message.synthetic,
            }
    return None


def classify_synthetic_message(message_id: str, mailbox: str = "demo-inbox") -> dict[str, str] | None:
    message = get_message(message_id, mailbox)
    if message is None:
        return None
    return {
        "message_id": message_id,
        "category": str(message["category"]),
        "method": str(message["method"]),
    }


def allowed_categories() -> tuple[str, ...]:
    return _CATEGORIES
