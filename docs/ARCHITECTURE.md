# AskNexa AI architecture

The README and FR-01 through FR-12 in [requirements](diagrams/01_Project_Requirements.md) define the core. [UI](UI.md) describes the additional workflows. [Database](DATABASE.md) and [REST](API.md) specify the boundaries.

## Runtime

Use a modular monolith. One Python package supplies the FastAPI application and a separate indexing worker. They share SQLAlchemy models, business rules and PostgreSQL. This keeps transactions and debugging straightforward while slow parsing and embedding run outside HTTP requests.

    Company browser → React admin → FastAPI admin routes → services
    Customer site → small JS loader → isolated React iframe → visitor routes → services
    Services → SQLAlchemy → PostgreSQL with pgvector
    Upload service → private storage ← indexing worker ← PostgreSQL jobs
    Worker → parsers → Sentence Transformers → versioned chunks in PostgreSQL
    Question service → Sentence Transformers → scoped search → Gemini API → citation check
    Offline notebooks ← synthetic or approved de-identified evaluation data

Use Vite for development and builds, JSX with semantic HTML and plain CSS for both interfaces. Share controls and styles. Keep form state local and fetch through a small client that handles timeouts and errors. Start with polling for jobs and ordinary JSON for chat. Use synchronous SQLAlchemy sessions scoped to a request or job. Release database connections before slow model calls. Load the pinned encoder once per process and bound concurrency to available memory.

## Proposed layout after approval

    AsknexaAi/
      AGENTS.md  PLANS.md  PROGRESS.md  README.md
      docs/                  diagrams, contracts, decisions and runbooks
      frontend/
        src/
          app/               routing, layouts and session state
          features/          auth, onboarding, knowledge, bots, chat, dashboard
          shared/            controls, API client and plain CSS
          widget/            iframe entry and minimal loader
      backend/
        app/
          main.py            FastAPI composition
          core/              configuration, authorization and logging
          db/                sessions, models and shared query rules
          features/          identity, companies, bots, knowledge, conversations, analytics
          rag/               parsing, splitting, encoding, search, prompts and citations
          adapters/          Gemini, mail and private storage
          workers/           job claiming, indexing and cleanup
        migrations/          Alembic revisions
        tests/               unit, integration, tenant isolation and fixtures
      research/
        notebooks/           exploration, retrieval and error analysis
        datasets/            synthetic fixtures and versioned labels
        reports/             metrics and experiment notes
      .github/workflows/     checks after approval
      deploy/                Docker and deployment notes later

Within a feature, separate HTTP routes, request/response schemas, services and repositories as complexity grows. Keep model experiments out of the request path. Promote useful notebook logic into tested Python functions.

## Trust boundaries

- Admin access uses password hashing with Argon2id, random opaque server sessions and Secure, HttpOnly, SameSite cookies with fixed expiry. Rotate on login, revoke on reset/logout, require CSRF protection and origin checks on writes. Rate-limit login and recovery. Store only token digests. Use generic recovery responses.
- Resolve membership on every request. Reject unauthorized bot, source, conversation and citation identifiers. Jobs inherit scope from their immutable database record. Use database policies as a second check. Test two companies and two bots in one company.
- Serve the iframe from a separate widget origin without admin cookies. Restrict embedding with a per-bot frame-ancestors policy. Check postMessage origin and source exactly. The loader requests a short-lived bootstrap grant from the registered site origin and passes it to the iframe. Exchange it once for an in-memory visitor token bound to one conversation. Public keys and origins cannot authenticate customers. Only publish explicitly approved public material. Recheck enabled state and limits on every turn.
- Use TLS, private storage, least-privilege database roles and server-only secrets. Log request IDs, timings, counts and error categories without raw questions, answers or file bodies. Apply per-IP, bot and company budgets, input limits, concurrency limits and provider timeouts. Avoid sending personal details to Gemini. Document external processing before pilot.
- Render model output and source text as escaped text. Treat documents and questions as untrusted data. No model tools, arbitrary links or direct file URLs. For future web import design separate network restrictions, redirect validation and size limits before allowing outbound requests.

## Knowledge lifecycle

Validate extension, media type, actual format, size and ownership before indexing. Use random storage keys outside the web root. Quarantine uploads, scan before processing and bound decompression, pages, memory and parsing time. Reject encrypted or image-only content with a clear explanation. Use pypdf, python-docx and UTF-8 text initially. Preserve PDF page numbers, DOCX headings/paragraphs or TXT line ranges.

Persist a pending source and durable job together after storage succeeds. Sweep orphan files if the transaction fails. Claim jobs with row locks and skip locked rows, commit a lease, then process outside the transaction. Use bounded retries and reclaim expired leases. Split within sections, starting around 200 tokens with 30 overlap subject to encoder limits. Normalize embeddings. Publish a full successful version atomically only if the source still exists and the lease is valid. Never mix encoder versions. Revoke visibility immediately on removal and queue physical cleanup.

## Answer path and evaluation

1. Validate caller, conversation, message length and budget. Deduplicate retries. Store the question and reserve a turn. Use independent questions initially to avoid hidden context leakage.
2. Encode with the active model. Search exact cosine distance within the company, bot and approved ready versions. Start with five passages, remove duplicates and fit a bounded context. If evidence falls below a calibrated threshold, offer support without calling Gemini.
3. Send the question and selected passages labeled with temporary IDs. Request grounded claims with IDs or an explicit abstention. Check every returned reference against that set and recheck publication before saving. Construct source labels and excerpts on the server. Invalid or missing references trigger abstention. Valid IDs alone cannot establish factual support.
4. Save reply, citations, latency and outcome together. Provider failure gets a retryable error. Never invent an answer. Deleted citations show “source unavailable”. Purge expired conversations and associated feedback on schedule. Explain that earlier answers can retain facts until transcript deletion.
5. Use Jupyter and Pandas to inspect labeled questions, expected passages and unanswerable cases. Split by source family to avoid duplicate leakage. Compare Scikit-learn TF-IDF with Sentence Transformers using identical chunks. Use NumPy for score distributions and latency percentiles. Tune chunk size, overlap, k and abstention on development data only. Freeze settings before held-out testing.
6. Report recall@5, reciprocal rank, unsupported-answer rate on unanswerable questions, human-reviewed claim support, abstention errors, p95 latency and cost per turn. Record sample counts, model revisions and failure examples. Agree quality targets before pilot. Any cross-tenant result blocks release.

## Growth and recovery

Start with private disk on one host and one PostgreSQL instance. Before scaling across hosts, move files behind the same adapter to shared private storage. Measure query plans and filtered recall before adding approximate vector indexes. Scale workers separately based on oldest pending job and memory. Track failed jobs, model latency, error rates and usage. Backup database and files together, encrypt backups, rehearse restores and reapply deletions after recovery. Apply Alembic once per release and preserve compatibility during rollback.
