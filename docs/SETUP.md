# Run the Phase 1 system check

The only screen is a development diagnostic. React asks FastAPI two questions. The live check shows whether Python responds. The ready check executes a vector distance query through SQLAlchemy, so it also exercises PostgreSQL and pgvector.

## Existing Ubuntu workspace

Run commands from the project root. The existing private PostgreSQL 18 cluster is in .local/data. It uses a local socket on port 55432, peer authentication and a project-local copy of the Ubuntu pgvector package. The machine's main database is independent. Keep the project in place because the local configuration uses absolute paths.

Check its status. Run the start command only if stopped.

```bash
/usr/lib/postgresql/18/bin/pg_ctl -D "$PWD/.local/data" status
/usr/lib/postgresql/18/bin/pg_ctl -D "$PWD/.local/data" -l "$PWD/.local/server.log" start
```

## Fresh checkout only

Use Python 3.14, Node 22.24 or compatible, PostgreSQL and its matching pgvector extension files. Provision separate empty databases named asknexa_dev and asknexa_test. Use a restricted application login and a migration login with schema privileges. Have the database administrator install the vector extension in each database if the migration login cannot create it. Keep credentials out of Git.

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

Edit backend/.env for the local roles, host and port. The example contains placeholders. DATABASE_URL is for normal API calls. MIGRATION_URL is for schema changes. TEST_ variants point only at asknexa_test. Return to the project root before continuing.

## Backend terminal

```bash
cd backend
source .venv/bin/activate
alembic upgrade head
alembic -x target=test upgrade head
python -m pytest -q
uvicorn app.main:create_app --factory --reload
```

Activation selects this project's Python packages. Alembic applies missing revisions in order. Revision 0001_vector enables vector operations. A downgrade leaves the extension installed because other tables may depend on it. Pytest checks the dedicated test database. Uvicorn serves FastAPI on http://127.0.0.1:8000/docs.

## Frontend terminal

```bash
cd frontend
npm ci
npm run build
npm run dev
```

The clean install uses package-lock.json. The build checks production compilation. Open http://localhost:5173 in the development server. Vite forwards /api to FastAPI. Confirm Online and Ready. Stop the API with Ctrl+C and select Check again to see Offline. Restart it and retry. A 503 readiness response means the API is reachable but its database check failed. Check the cluster and both migration targets.

Stop both development servers with Ctrl+C in their terminals. For the existing private cluster, stop it from the root with the following command when finished.

```bash
/usr/lib/postgresql/18/bin/pg_ctl -D "$PWD/.local/data" stop
```

## Git and GitHub

Use a feature branch, review staged changes with git diff --cached and run both test and build commands before pushing. The public workflow runs separate frontend and backend jobs. It uses an ephemeral PostgreSQL database and needs no customer secrets. Never add .local, .env, uploads, private notebooks or customer data. Keep original design exports external.
