"""Shopify Webhook HMAC-SHA256 signature verification helper."""
import base64
import hashlib
import hmac


def verify_shopify_hmac(raw_body: bytes, hmac_header: str | None, webhook_secret: str) -> bool:
    """Validate X-Shopify-Hmac-Sha256 base64 digest using constant-time comparison."""
    if not webhook_secret or not hmac_header:
        return False

    digest = hmac.new(
        webhook_secret.encode("utf-8"),
        raw_body,
        hashlib.sha256,
    ).digest()
    computed = base64.b64encode(digest).decode("ascii")
    return hmac.compare_digest(computed, hmac_header.strip())
