import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from email_intelligence_mcp.service import (
    classify_message,
    get_message,
    inventory_messages,
    search_messages,
)


class SyntheticEmailServiceTests(unittest.TestCase):
    def test_inventory_returns_metadata_without_message_body(self):
        rows = inventory_messages("demo-inbox", limit=10)
        self.assertGreaterEqual(len(rows), 3)
        self.assertTrue(all(row["synthetic"] for row in rows))
        self.assertTrue(all("body" not in row for row in rows))

    def test_search_returns_matching_synthetic_message_metadata(self):
        rows = search_messages("invoice", mailbox="demo-inbox")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["message_id"], "DEMO-MSG-1001")
        self.assertTrue(rows[0]["synthetic"])

    def test_get_message_returns_body_only_for_exact_demo_id(self):
        message = get_message("DEMO-MSG-1001", mailbox="demo-inbox")
        self.assertIn("synthetic", message["body"].lower())
        self.assertIsNone(get_message("REAL-MESSAGE-ID", mailbox="demo-inbox"))

    def test_classification_is_rule_based_and_explains_the_match(self):
        self.assertEqual(classify_message("Invoice details", "Please review invoice 1001.")["category"], "finance")
        self.assertEqual(classify_message("Project sync", "Can we schedule a meeting?")["category"], "scheduling")
        result = classify_message("Status note", "The demo service is available.")
        self.assertEqual(result["category"], "operations")
        self.assertIn("method", result)
        self.assertEqual(result["method"], "keyword_rules")

    def test_inventory_and_search_validate_mailbox_limit_and_query(self):
        with self.assertRaises(ValueError):
            inventory_messages("real-inbox")
        with self.assertRaises(ValueError):
            inventory_messages("demo-inbox", limit=0)
        with self.assertRaises(ValueError):
            search_messages("", mailbox="demo-inbox")


if __name__ == "__main__":
    unittest.main()
