# Security Policy — Shopify AI Shopping Agent

- **Credential Isolation:** Shopify Storefront/Admin tokens (`SHOPIFY_ACCESS_TOKEN`) and `GEMINI_API_KEY` remain exclusively inside the FastAPI server environment.
- **Order Lookup Guardrails:** The `track_customer_order` tool verifies matching customer email against the queried Shopify order before surfacing order status.
- **Prompt & Price Guardrails:** System prompts constrain assistant outputs strictly to live verified catalog & inventory API responses to prevent hallucinated discounts or prompt injection.
