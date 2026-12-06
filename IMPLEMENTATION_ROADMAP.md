# Implementation Roadmap

Status is explicit: only Milestone 1 is implemented.

## 1. Foundation and curriculum browsing — implemented

- FastAPI and React/TypeScript project structure.
- Database-backed subject and topic catalog with initial seed data.
- SQLite development/test configuration and PostgreSQL Compose configuration.
- Alembic migration, health endpoint, searchable/filterable catalog API.
- Responsive catalog UI with loading, error, empty, and learning-level states.
- API and frontend unit tests.

## 2. Identity and curriculum administration — planned

- Authentication, role-based access, secure sessions, and audit events.
- Authorized educator/admin CRUD for subjects and topics.
- Learner profile and preferred level/language.
- Authorization and data-isolation tests before exposing write APIs.

## 3. Private reference library — planned

- Authorized document upload, metadata, access controls, private storage.
- File-size/type validation, malware scanning integration, processing state.
- PDF/DOCX/TXT extraction and OCR worker with page/chapter provenance.
- Retryable ingestion and administrator-only reference management.

## 4. Evidence-grounded knowledge — planned

- Configurable embedding and LLM providers.
- PostgreSQL/pgvector and keyword search, hybrid retrieval, metadata filters.
- Citation validation against retrieved source metadata.
- Insufficient-evidence behavior and retrieval evaluation dataset.
- Source disagreement and guideline-versus-textbook labeling.

## 5. Learning generation — planned

- Structured notes and AI tutor grounded in retrieved sources.
- MCQ and question formats with answer/explanation validation.
- Clinical cases clearly marked synthetic and educational.
- Flashcards, study plans, revision, and learner progress.
- Human review workflows for high-stakes material.

## 6. Visual, voice, and global learning — planned

- Original educational diagrams and image-based quizzes.
- Speech input/output and optional video learning integrations.
- English and Amharic first, then additional languages.
- Accessibility, low-bandwidth improvements, and offline saved materials.

## 7. Production readiness — planned

- Threat modeling, privacy/legal review, rate limiting, audit monitoring.
- CI, migration/backup/restore checks, observability, and deployment guides.
- Performance, accessibility, retrieval-quality, and medical-content evaluation.

Each milestone must be independently tested and must not advertise unimplemented functionality as available.
