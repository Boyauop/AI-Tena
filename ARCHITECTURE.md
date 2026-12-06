# Architecture

## Current system

```text
React + TypeScript (Vite)
        │ same-origin /api proxy in development
        ▼
FastAPI REST API ── SQLAlchemy ── SQLite (default) or PostgreSQL
        │
        └── Alembic-managed curriculum schema
```

The web client fetches the catalog from `GET /api/v1/curriculum`. Search and domain filters are passed to the API; results and topic counts are derived from persisted curriculum rows. The seed catalog initializes an empty database without overwriting administrator changes. The first migration owns the schema.

## Backend boundaries

- `app/main.py`: API construction, lifecycle, health and curriculum routes.
- `app/database.py`: database URL, engine, sessions, and dependency.
- `app/models.py`: relational curriculum entities.
- `app/schemas.py`: validated API response contracts.
- `app/catalog.py`: initial seed catalog.
- `alembic/`: versioned schema history.
- `tests/`: API behavior using isolated SQLite databases.

The catalog is designed to be data-driven. Public write routes are deliberately absent until authentication and role-based authorization are implemented.

## Frontend boundaries

- `src/api.ts`: typed API access and explicit errors.
- `src/types.ts`: client-side API contracts.
- `src/App.tsx`: catalog browsing, filtering, and learning-level selection.
- `src/styles.css`: responsive accessible presentation.

## Planned evolution

1. Add identity, roles, and user-data isolation before any protected write operation.
2. Add private reference metadata, upload validation, storage abstraction, and background ingestion.
3. Add extraction/OCR, chunk metadata, embedding abstraction, hybrid retrieval, and citation validation.
4. Add LLM provider abstraction and source-grounded learning generation with medical-safety controls.
5. Add assessments, tutor sessions, educator tools, progress, and multilingual learning behind authenticated APIs.

PostgreSQL is the Compose database target. SQLite remains the zero-setup development and test option. Redis, object storage, pgvector, and workers should be added alongside the first feature that uses each rather than as unused infrastructure.
