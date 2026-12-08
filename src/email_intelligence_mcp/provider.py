from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True, slots=True)
class EmailRecord:
    message_id: str
    mailbox: str
    sender: str
    subject: str
    received_at: str
    body: str
    synthetic: bool = True


class MailboxProvider(Protocol):
    def mailbox_names(self) -> list[str]: ...
    def fetch_messages(self, mailbox: str) -> list[EmailRecord]: ...


class SyntheticMailboxProvider:
    """In-memory provider for the portfolio demo; it never opens an IMAP socket."""

    _messages = (
        EmailRecord(
            message_id="DEMO-MSG-1001",
            mailbox="demo-inbox",
            sender="billing@example.test",
            subject="Synthetic invoice for demo order 1001",
            received_at="2026-01-15T10:00:00Z",
            body="This is a synthetic invoice message for portfolio testing. No payment is requested.",
        ),
        EmailRecord(
            message_id="DEMO-MSG-1002",
            mailbox="demo-inbox",
            sender="alex@example.test",
            subject="Synthetic project sync",
            received_at="2026-01-16T13:30:00Z",
            body="Could we schedule a meeting to review the demo milestone? This message is fictional.",
        ),
        EmailRecord(
            message_id="DEMO-MSG-1003",
            mailbox="demo-inbox",
            sender="system@example.test",
            subject="Synthetic service status note",
            received_at="2026-01-17T08:15:00Z",
            body="The portfolio demo service is available. This is generated fixture content.",
        ),
    )

    def mailbox_names(self) -> list[str]:
        return ["demo-inbox"]

    def fetch_messages(self, mailbox: str) -> list[EmailRecord]:
        if mailbox not in self.mailbox_names():
            raise ValueError("mailbox is not allowlisted in the synthetic provider")
        return [message for message in self._messages if message.mailbox == mailbox]
