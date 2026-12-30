"""Stdlib unittest suite for webhook HMAC verification, intent routing & module compilation."""
import base64
import hashlib
import hmac
import pathlib
import py_compile
import sys
import unittest

BACKEND_ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app.core.intent_router import classify_customer_intent  # noqa: E402
from app.core.webhook_verify import verify_shopify_hmac  # noqa: E402
from app.services.policies import get_store_policy  # noqa: E402


class ShopifySecurityAndRoutingTests(unittest.TestCase):
    def test_verify_shopify_hmac_accepts_valid_and_rejects_tampered(self):
        secret = "shpss_test_secret_2026"
        payload = b'{"id": 9041, "total_price": "1499.00"}'
        valid_sig = base64.b64encode(
            hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).digest()
        ).decode("ascii")

        self.assertTrue(verify_shopify_hmac(payload, valid_sig, secret))
        self.assertFalse(verify_shopify_hmac(b'{"id": 9041, "total_price": "0.01"}', valid_sig, secret))
        self.assertFalse(verify_shopify_hmac(payload, None, secret))
        self.assertFalse(verify_shopify_hmac(payload, valid_sig, ""))

    def test_intent_classifier_escalates_chargebacks_and_low_confidence_prompts(self):
        order = classify_customer_intent("Where is my order #1234?")
        self.assertEqual(order.intent, "order_tracking")
        self.assertFalse(order.escalate_to_human)

        dispute = classify_customer_intent("Need a human supervisor for bank chargeback")
        self.assertEqual(dispute.intent, "human_escalation")
        self.assertTrue(dispute.escalate_to_human)

        uncertain = classify_customer_intent("Hello")
        self.assertLess(uncertain.confidence, 0.5)
        self.assertTrue(uncertain.escalate_to_human)

    def test_unknown_policy_topic_fails_closed(self):
        resp = get_store_policy("secret_internal_discounts")
        self.assertIn("not found", resp)

    def test_all_backend_modules_compile(self):
        for py_file in (BACKEND_ROOT / "app").rglob("*.py"):
            py_compile.compile(str(py_file), doraise=True)


if __name__ == "__main__":
    unittest.main()
