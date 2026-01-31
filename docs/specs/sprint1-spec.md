# Sprint 1 Technical Spec

**Stories:** S1-003, S1-001, S1-002
**Status:** Proposed
**Author:** TL
**Date:** 2026-01-31

---

## 1. Architecture Decisions

### 1.1 SQLAlchemy ORM vs Raw SQL

**Decision: SQLAlchemy ORM with async driver (aiosqlite)**

Rationale:
- Standard FastAPI pattern, well-documented
- Pydantic model integration for request/response mapping
- Migration-ready for future sprints (Alembic)
- Type safety on DB operations
- Minimal overhead for 2 tables, but scales as product grows

Trade-off: Adds sqlalchemy + aiosqlite dependencies. Acceptable for maintainability.

### 1.2 Sync vs Async DB Access

**Decision: Async (AsyncSession)**

FastAPI is async-first. Using async sessions avoids blocking the event loop on DB calls. SQLite with aiosqlite supports this.

### 1.3 Response Format

**Decision: Direct objects/lists (no wrapper)**

- POST endpoints return the created object directly
- GET list endpoints return a JSON array directly
- Consistent with FastAPI conventions and keeps responses simple

---

## 2. Project Structure

```
backend/
  pyproject.toml
  app/
    __init__.py
    main.py            # FastAPI app, lifespan events, health check
    database.py        # Engine, async session factory, Base declarative
    models/
      __init__.py
      project.py       # Project ORM model
      review.py        # Review ORM model
    schemas/
      __init__.py
      project.py       # Pydantic request/response schemas
      review.py        # Pydantic request/response schemas
    routers/
      __init__.py
      projects.py      # /projects endpoints
      reviews.py       # /projects/{id}/reviews endpoints
    crud/
      __init__.py
      project.py       # Project DB operations
      review.py        # Review DB operations
  tests/
    __init__.py
    conftest.py        # Fixtures: test client, in-memory test DB
    test_health.py
    test_projects.py
    test_reviews.py
```

**Key patterns:**
- Separation of concerns: models (ORM) / schemas (Pydantic) / crud (DB ops) / routers (endpoints)
- Database created on app startup via lifespan event
- SQLite file stored at `backend/freedooom.db` (gitignored)
- Test DB uses separate in-memory SQLite instance

---

## 3. Database Schema

### projects

| Column         | Type     | Constraints                    |
|----------------|----------|--------------------------------|
| id             | INTEGER  | PK, autoincrement              |
| name           | TEXT     | NOT NULL                       |
| description    | TEXT     | nullable                       |
| repository_url | TEXT     | nullable                       |
| created_at     | DATETIME | NOT NULL, server default utcnow|

### reviews

| Column        | Type     | Constraints                          |
|---------------|----------|--------------------------------------|
| id            | INTEGER  | PK, autoincrement                    |
| project_id    | INTEGER  | FK -> projects.id, NOT NULL          |
| reviewer_name | TEXT     | nullable                             |
| content       | TEXT     | NOT NULL                             |
| rating        | INTEGER  | nullable, CHECK(rating >= 1 AND <= 5)|
| created_at    | DATETIME | NOT NULL, server default utcnow      |

**Foreign key:** reviews.project_id references projects.id with CASCADE delete.

---

## 4. API Endpoints

### 4.1 GET / (Health Check)

- **Response 200:**
  - Fields: app (string), version (string), status (string)
  - Example values: "freedooom", "0.1.0", "healthy"

### 4.2 POST /projects

- **Request body:**
  - name: string, **required**, non-empty
  - description: string, optional
  - repository_url: string, optional
- **Response 201:** Created project object (id, name, description, repository_url, created_at)
- **Response 422:** Validation error if name missing or empty

### 4.3 GET /projects

- **Response 200:** JSON array of project objects
- Returns empty array if no projects exist

### 4.4 POST /projects/{project_id}/reviews

- **Path param:** project_id (integer)
- **Request body:**
  - reviewer_name: string, optional
  - content: string, **required**, non-empty
  - rating: integer, optional, must be 1-5 if provided
- **Response 201:** Created review object (id, project_id, reviewer_name, content, rating, created_at)
- **Response 404:** Project not found (return error message)
- **Response 422:** Validation error if content missing/empty or rating out of range

### 4.5 GET /projects/{project_id}/reviews

- **Path param:** project_id (integer)
- **Response 200:** JSON array of review objects for the given project
- **Response 404:** Project not found
- Returns empty array if project exists but has no reviews

---

## 5. Dependencies

| Package     | Purpose                    |
|-------------|----------------------------|
| fastapi     | Web framework              |
| uvicorn     | ASGI server                |
| sqlalchemy  | ORM                        |
| aiosqlite   | Async SQLite driver        |
| pydantic    | Validation (bundled w/ FA) |
| pytest      | Testing                    |
| httpx       | Async test client          |
| pytest-asyncio | Async test support      |

---

## 6. Acceptance Criteria (TDD + QA)

### S1-003: Project Setup & DB Foundation

| # | Criterion | Testable By |
|---|-----------|-------------|
| 1 | App starts without errors on configured port | QA: curl health endpoint |
| 2 | GET / returns health check with app name and status | TDD + QA |
| 3 | SQLite DB file created on startup | TDD: check file exists after app init |
| 4 | Both tables (projects, reviews) exist in DB | TDD: inspect table names |
| 5 | pyproject.toml defines all dependencies | QA: fresh install + run |
| 6 | App runs via `uv run uvicorn app.main:app` | QA: manual verification |

### S1-001: Project Submission & Listing API

| # | Criterion | Testable By |
|---|-----------|-------------|
| 1 | POST /projects with valid data returns 201 + project with ID | TDD + QA |
| 2 | POST /projects without name returns 422 | TDD + QA |
| 3 | POST /projects with empty name returns 422 | TDD |
| 4 | GET /projects returns 200 + list of all projects | TDD + QA |
| 5 | GET /projects returns empty list when no projects exist | TDD |
| 6 | Created project persists across requests (GET after POST) | TDD + QA |
| 7 | Project response includes: id, name, description, repository_url, created_at | TDD |

### S1-002: Review Submission & Listing API

| # | Criterion | Testable By |
|---|-----------|-------------|
| 1 | POST /projects/{id}/reviews with valid data returns 201 + review | TDD + QA |
| 2 | POST /projects/{id}/reviews without content returns 422 | TDD + QA |
| 3 | POST /projects/{id}/reviews with invalid rating returns 422 | TDD |
| 4 | POST /projects/{invalid_id}/reviews returns 404 | TDD + QA |
| 5 | GET /projects/{id}/reviews returns 200 + reviews for that project | TDD + QA |
| 6 | GET /projects/{invalid_id}/reviews returns 404 | TDD + QA |
| 7 | GET returns empty list for project with no reviews | TDD |
| 8 | Reviews are scoped to their project (no cross-project leaking) | TDD |
| 9 | Rating is optional; omitting it still creates review | TDD |
| 10 | Review response includes: id, project_id, reviewer_name, content, rating, created_at | TDD |

---

## 7. Implementation Order

1. **S1-003 first** - Project setup, DB, health check (foundation)
2. **S1-001 second** - Projects CRUD (reviews depend on projects existing)
3. **S1-002 third** - Reviews CRUD (depends on projects table + endpoints)

Each story should be a separate feature branch merged after TL review.

---

## 8. Out of Scope (Sprint 1)

- Authentication / authorization
- Pagination on list endpoints
- Search / filtering
- Frontend
- CI/CD pipeline
- Database migrations (Alembic) - tables created via create_all on startup
