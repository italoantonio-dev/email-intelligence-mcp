# Email Intelligence MCP — Synthetic Demo

A local MCP server for synthetic email inventory, search, retrieval, and transparent rule-based classification. The provider is an in-memory simulator: this project does **not** connect to IMAP, email accounts, message stores, or external services.

> **Safety boundary:** Every sender, subject, timestamp, and message body is fictional fixture data. The server uses MCP over local STDIO and opens no network listener. It has no send, delete, or mailbox-modification tools.

## Architecture

```mermaid
flowchart LR
    C[Local MCP client] <-->|STDIO| M[FastMCP server]
    M --> T[Read-only tools]
    T --> S[Email service]
    S --> K[Keyword-rule classifier]
    S --> P[Synthetic mailbox provider]
    P --> D[(Three fictional messages<br/>in memory)]
```

The `MailboxProvider` protocol is the boundary for a future adapter. The supplied `SyntheticMailboxProvider` implements only fixed in-memory fixtures and never opens an IMAP socket.

## Capabilities

- List the single allowlisted mailbox (`demo-inbox`).
- Inventory bounded message metadata without returning message bodies.
- Search the synthetic fixture set by sender, subject, or body text; results contain metadata only.
- Retrieve one message by an exact `DEMO-MSG-*` identifier.
- Classify a fixture with transparent keyword rules (`finance`, `scheduling`, or `operations`). Results identify `keyword_rules` as the method.
- Use synthetic `.test` sender addresses and clearly marked fixture content.

No LLM is used. The classifier is deterministic keyword matching, not an AI model or semantic classifier.

## Install and run

Requirements: Python 3.12 or newer.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH=src python -m email_intelligence_mcp.server
```

The server uses STDIO. Configure an MCP client to launch the command from the repository root with `PYTHONPATH=src`; there is no HTTP URL or external account credential. Stop the local client/server session when finished.

## Run the local tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The tests exercise the synthetic service and the MCP tool catalog. No mailbox, account, or production system was contacted.

## Technical description

`provider.py` defines an email-record model, a provider protocol, and a fixed in-memory implementation. `service.py` validates the mailbox, caps result counts and query length, returns metadata for inventory/search, restricts retrieval to exact demo identifiers, and labels rule-based classifications. `server.py` exposes these functions as five read-only MCP tools over STDIO.

## Limitations

- No IMAP connection, OAuth, mail-server authentication, pagination over a real provider, or synchronization.
- No real mail, attachments, thread grouping, message actions, send/reply, delete, or mark-read operations.
- Classification is a few keyword rules; it does not use an LLM, embeddings, or confidence scores.
- The in-memory fixtures disappear when the process exits.
- This project does not demonstrate production email security, retention, privacy, or compliance controls.

## 60-second walkthrough

1. Show the diagram and point out that the provider is a local simulator.
2. Call `list_mailboxes` and `inventory_messages`; note that inventory omits body text.
3. Search for `invoice`, then retrieve `DEMO-MSG-1001` by exact demo ID.
4. Call `classify_message` and explain the keyword-based category and method.
5. Show that the tool list contains no send, delete, or mailbox mutation operation.
6. State that no real email account or message was accessed.

## LinkedIn project description

**Email Intelligence MCP — Synthetic Demo** is a local, read-only MCP server for email inventory, search, retrieval, and simple rule-based classification. It uses a simulated in-memory provider and fictional `.test` messages, with no IMAP connection, real mailbox data, or message-changing tools. The classifier uses transparent keyword rules rather than an LLM, making the current scope and limitations explicit.

## LinkedIn post draft

I’ve prepared **Email Intelligence MCP**, a small local demo of how an agent could discover and retrieve email information through narrow MCP tools.

The project uses an in-memory provider with fictional messages. It supports metadata inventory, search, exact-ID retrieval, and a transparent keyword-based classification step. Inventory and search return metadata without message bodies, and the server runs over local STDIO rather than opening a network listener.

Important scope note: this version does not connect to IMAP or any real mailbox, does not use an LLM for classification, and cannot send, delete, or modify messages. It’s a synthetic engineering demo—not a claim of production email integration.

#AppliedAI #MCP #EmailAutomation #Python #AIEngineering #AgenticAI
