# Architecture Overview — shopify-ai-agent

> **Project:** 🛒 Shopify AI Agent  
> **Classification:** Applied Generative AI & Full-Stack Web Application  
> **Last Verified:** 2026-12-21

## 1. System Structure
- **Repository Footprints:** `81` tracked files across top-level directories:
- `.ci/`
- `.github/`
- `assets/`
- `backend/`
- `docs/`
- `widget/`
- **Detected Stack & Libraries:** @types/react, @types/react-dom, @vitejs/plugin-react, FastAPI, Pydantic, Python, autoprefixer, postcss, react, react-dom, tailwindcss
- **Automation & CI:** `.github/workflows/ci.yml`

## 2. Logical Data & Control Flow

```mermaid
flowchart LR
    User["User / Reviewer Client"] --> Surface["Presentation / Entry Layer (shopify-ai-agent)"]
    Surface --> Core["Core Processing / Static Assets / Domain Rules"]
    Core --> Storage["Persistence / Output Layer"]
```

## 3. Architectural Boundaries & Design Principles
- **Separation of Concerns:** UI views, domain logic, configuration templates, and security documentation live in distinct directories with zero mixed secret material.
- **Configuration Hygiene:** Runtime credentials (where applicable) are excluded via `.gitignore` and injected solely through server/build environment variables—never bundled into tracked source files.
- **Verification Discipline:** Repository changes follow branch-based PR review and automated status checks before landing on `main`.
