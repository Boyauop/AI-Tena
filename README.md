# AI Tena (AI ጤና)

**Your Global AI Health Learning Companion.**

AI Tena is a health-sciences education platform in development. Its first working milestone provides a searchable, persistent curriculum catalog through a FastAPI backend and a responsive React application. AI-generated answers, textbook ingestion, and learner accounts are not yet implemented; the interface does not pretend otherwise.

## Current milestone

- Browse an extensible catalog spanning basic, disease, clinical, public-health, and allied-health sciences.
- Search subjects and topics, filter by health-science domain, and choose a learning level.
- Read curriculum data from the backend API, with an explicit loading, empty, and error state.
- Persist curriculum records in SQLAlchemy-supported SQLite or PostgreSQL.
- Seed the initial catalog and manage its schema with Alembic.

## Repository structure

```text
api/
  alembic/              Database migrations
  app/                  FastAPI application, curriculum models and seed data
  tests/                Backend API tests
web/
  src/                  React + TypeScript application
  index.html
ARCHITECTURE.md
IMPLEMENTATION_ROADMAP.md
PROJECT_AUDIT.md
SECURITY.md
```

## Run locally

Requirements: Python 3.11+ and Node.js 20+.

### Backend

```bash
cd api
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

The API is available at <http://localhost:8000>; interactive API documentation is at <http://localhost:8000/docs>. By default the database is `api/ai_tena.db`. To use PostgreSQL, set `DATABASE_URL`, for example:

```bash
export DATABASE_URL='postgresql+psycopg://ai_tena:change-me@localhost:5432/ai_tena'
```

### Frontend

```bash
cd web
npm install
npm run dev
```

Open <http://localhost:5173>. The Vite development server proxies `/api` requests to `http://localhost:8000`.

### Docker Compose

```bash
docker compose up --build
```

The web app is served at <http://localhost:5173>. PostgreSQL data is kept in the named `postgres_data` volume. Configure `POSTGRES_PASSWORD` in an untracked root `.env` file before using Compose beyond local development.

### Tests

```bash
cd api
pytest
cd ../web
npm test
npm run build
```

## Safety and scope

AI Tena is for education, not diagnosis or personalized treatment. The first milestone contains no LLM integration and no medical reference content. Only upload documents you are authorized to use; never commit textbooks, secrets, or private documents to this repository. See [SECURITY.md](./SECURITY.md) for current controls and gaps, [ARCHITECTURE.md](./ARCHITECTURE.md) for system boundaries, and [IMPLEMENTATION_ROADMAP.md](./IMPLEMENTATION_ROADMAP.md) for planned milestones.
