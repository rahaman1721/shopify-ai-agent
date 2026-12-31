"""Unit tests checking ChatRequest bounds & store policy topic allowlist."""
import ast
import pathlib
import sys
import unittest

BACKEND_ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app.services.policies import POLICY_TOPICS, get_store_policy  # noqa: E402


class SchemaAndPolicyContractTests(unittest.TestCase):
    def test_all_expected_policy_topics_present(self):
        self.assertEqual(
            POLICY_TOPICS,
            ["shipping", "returns", "refunds", "exchanges", "warranty"],
        )
        for topic in POLICY_TOPICS:
            text = get_store_policy(topic)
            self.assertTrue(len(text) > 10)

    def test_chat_request_bounds_in_schemas_py(self):
        src = (BACKEND_ROOT / "app" / "models" / "schemas.py").read_text(encoding="utf-8")
        self.assertIn("max_length=1000", src)
        self.assertIn("max_length=20", src)
        ast.parse(src)


if __name__ == "__main__":
    unittest.main()
