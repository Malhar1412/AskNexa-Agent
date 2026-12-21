# Working on AskNexa AI

Planning only until the owner approves implementation. Start with README.md, docs/diagrams/01_Project_Requirements.md, PLANS.md and PROGRESS.md. Follow [architecture](docs/ARCHITECTURE.md), [data](docs/DATABASE.md), [HTTP](docs/API.md) and [UI](docs/UI.md). Record changes to scope and decisions in these documents.

- Preserve the five Stitch originals in the external screens/ folder and the archive. Treat mock data, links and dependencies as visual references only. Build accessible semantic HTML using React, Vite, JavaScript, JSX and plain CSS. No TypeScript or Tailwind CSS.
- Use Python, FastAPI, SQLAlchemy, Alembic and PostgreSQL with pgvector. No alternate backend frameworks, Firebase or Supabase. Use Sentence Transformers for embeddings and Gemini API for grounded generation. Keep Pandas, NumPy, Scikit-learn and Jupyter Notebook experiments separate from serving.
- After approval use Git and GitHub with small feature branches and reviewed changes. Docker comes later. Check ignore rules before staging. Never commit credentials, uploads, private transcripts, model caches or notebook outputs containing customer data.
- Validate input at the API boundary. Authorize every resource using server-side identity and company plus bot scope. Require negative cross-company and cross-bot tests for new data paths. Never expose private file paths or credentials to the browser.
- Keep routes thin. Put rules in services, queries in repositories and external calls behind replaceable adapters. Pair schema changes with reviewed Alembic migrations. Keep a documented recovery path for destructive changes.
- For each approved slice add Pytest coverage, run relevant tests and report actual results. Test database behavior against PostgreSQL with pgvector. Use Gemini fakes by default. Check keyboard, mobile and failure states manually. Update PROGRESS.md with evidence and next steps. Avoid unrelated refactors.
