# AskNexa AI development plan

**Plan approved through Phase 1. Phase 2 requires separate approval.** The first release should let a company owner publish a website assistant and a visitor independently verify its answer. Start with one owner and one bot per company. Design relationships for additional bots without building plan enforcement or team management yet.

## Release demonstration

Create two companies with different return policies. Upload a PDF to each, then ask the same question. Each answer must cite only its own policy and open the relevant excerpt. An unsupported question must offer the correct support contact. Pause one widget and confirm its existing visitors cannot send more messages. The other company must continue working. Remove a source and check that it disappears from retrieval and citation previews.

## Ordered phases and exit checks

Each phase builds on the previous one. Work in small end-to-end features. Pair each feature with Pytest and a short manual walkthrough.

| Phase | Deliverable and learning goal | Evidence before moving on |
|---|---|---|
| 0 · Design | Review [UI](docs/UI.md), [system](docs/ARCHITECTURE.md), [schema](docs/DATABASE.md) and [API](docs/API.md). | Owner approves scope and assumptions. |
| 1 · Foundations | Check Git root and remotes, correct gitignore to .gitignore after review, publish the GitHub workflow to the approved public repository. Set up Vite and FastAPI, isolated Python environment, configuration, development and test PostgreSQL, pgvector and Alembic. | Fresh database migrates successfully. Health checks, initial Pytest and frontend build pass locally and in GitHub Actions. |
| 2 · Identity | Learn form handling, transactions and sessions. Build landing, registration, verification, login, reset, company profile, draft bot and resumable wizard shell. | Reload resumes saved steps. Expired links, logout, CSRF and unauthorized company access tested. |
| 3 · Knowledge | Learn file handling and durable jobs. Start with TXT, then text PDFs and DOCX. Add source management, extraction, preview, retry and deletion. | Duplicate submission is safe. A crashed worker recovers. Unsupported, scanned and malformed files explain what to fix. |
| 4 · Retrieval | Learn embeddings, vector queries and evaluation. Add versioned indexing, internal search and a labeled Jupyter experiment. | Compare lexical and semantic results, publish measured recall and failure examples, choose threshold on development data. Verify isolation before Gemini. |
| 5 · Grounded chat | Connect Gemini to the private playground. Add citations, abstention, history and feedback. | Held-out evaluation reviewed. Missing evidence, invalid references, prompt injection and provider timeouts covered. |
| 6 · Publication | Finish styling, integration, activation and isolated visitor widget. | Test install on a separate site, verify origin rules, quotas, pause, deletion, mobile layout and keyboard access. Run release demonstration. |
| 7 · Pilot | Connect dashboard, transcripts, basic metrics, retention controls and settings. Finish public content and pilot support procedures. | Reconcile metrics against known fixtures. Review privacy, cost, accessibility, backup restoration and abuse controls before inviting users. |
| 8 · Operations | Introduce Docker for API, worker and frontend delivery. Document migrations, rollback, managed secrets and incident response. | Staging smoke test, restore drill and load test pass against agreed budgets before production. |
| Later · Expansion | Prioritize from pilot evidence. Consider URL ingestion, CSV, OCR, logos, team access, multiple bots, social login, paid plans and real handoff. | Approve separate designs for billing, outbound fetching and customer data sharing before enabling them. |

## Decisions for approval

Proposed pilot defaults are a free private pilot, English text, 25 MB per file, one website origin per bot, and 30-day transcript retention. Confirm provider data handling, processing region, permitted public material, email delivery service and cost limits before real customer use. Keep prices, trials, unlimited usage, uptime, speed and accuracy promises out of public copy until verified. Hold voice, multilingual support and advanced analytics for later.
