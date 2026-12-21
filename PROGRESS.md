# AskNexa AI progress

**Phase 1 verified locally and on GitHub. Phase 2 awaits separate approval.**

## Phase 0 · Planning

Reviewed the README, requirements and five Stitch HTML files. See [roadmap](PLANS.md), [screen audit](docs/UI.md), [architecture](docs/ARCHITECTURE.md), [database](docs/DATABASE.md) and [API](docs/API.md). The original files remain external and unchanged. The shared Stitch stylesheet was absent.

## Phase 1 · Foundations

- Connected Git to the owner-approved public repository Malhar1412/AskNexa-Agent. Preserved its initial commit. Corrected the ignore filename and excluded local environments, databases, credentials and generated output.
- Added a React/Vite diagnostic page using JSX and plain CSS. The Vite development proxy forwards health checks to FastAPI.
- Created an isolated Python environment with pinned dependencies. Added SQLAlchemy connectivity, separate migration configuration, two health endpoints and Pytest checks.
- Provisioned private local PostgreSQL 18 development and test databases with pgvector. The API uses a restricted role. No customer tables exist.
- Added GitHub Actions checks for the production build and a fresh test database. See [setup](docs/SETUP.md) for startup and verification instructions.

### Evidence

- Both fresh databases reached Alembic head 0001_vector. The real vector distance query succeeded.
- Four Pytest cases passed, covering readiness, simulated database loss with safe errors and two wrong-database guards. Python dependency checks passed.
- Clean npm install and production build passed. Browser checks at 320px and 1280px verified keyboard retry, simulated outage, recovery and no horizontal overflow.
- All five original HTML checksums matched. Git ignored local settings, cluster files and dependencies.
- [GitHub Actions run 50869961606](https://github.com/Malhar1412/AskNexa-Agent/actions/runs/50869961606) passed for commit 4523721. The frontend build and backend migration and Pytest checks succeeded on clean runners.

## Next checkpoint

Review Phase 1 and request explicit approval before identity work. No authentication, company management, onboarding, AI processing, product UI or deployment has started.
