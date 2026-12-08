import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fastmcp import Client
from email_intelligence_mcp.server import mcp


class EmailMCPToolTests(unittest.IsolatedAsyncioTestCase):
    async def test_server_exposes_only_read_only_synthetic_tools(self):
        async with Client(mcp) as client:
            tools = await client.list_tools()
        names = {tool.name for tool in tools}
        self.assertEqual(
            names,
            {
                "list_mailboxes",
                "inventory_messages",
                "search_messages",
                "get_message",
                "classify_message",
            },
        )
        self.assertFalse(any(name.startswith(("send_", "delete_", "mark_")) for name in names))

    async def test_search_tool_uses_demo_provider(self):
        async with Client(mcp) as client:
            result = await client.call_tool("search_messages", {"query": "invoice"})
        self.assertFalse(result.is_error)
        self.assertIn("DEMO-MSG-1001", str(result.content))
        self.assertIn("synthetic", str(result.content).lower())


if __name__ == "__main__":
    unittest.main()
