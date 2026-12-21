# Privacy & Data Map — shopify-ai-agent

> **Applicable Standard:** Privacy-by-Design & India DPDP Act 2023 (where personal data is processed)  
> **Last Verified:** 2026-12-21

## 1. Data Inventory
| Data Category | Description in `shopify-ai-agent` | Storage / Retention |
|---|---|---|
| **Collected Data** | User chat prompts, session IDs, uploaded design/storefront query context, and transient API request telemetry. | Scoped strictly to functional purpose; minimized by default. |
| **Third-Party Processors** | Google Gemini API / Groq API / Shopify API (server-side proxy authenticated via environment secrets). | Documented & limited to explicit runtime needs. |
| **Repository Logs / Secrets** | No production customer PII, passwords, or private keys committed to Git. | Zero PII retention in version control. |

## 2. Data Protection Controls
- **Data Minimization:** Only fields required for the repository's documented functionality are referenced.
- **No Sensitive Leakage:** Demo/test fixtures avoid real user emails, credentials, or production dumps.
- **Access & Deletion:** Where persistent accounts exist (`pooja-admin-portal`, `pooja-coconut-scan-ai`), self-service deletion (`/account-deletion`), privacy notices, and role-scoped authorization (`owner` / `admin`) govern data lifecycle.
