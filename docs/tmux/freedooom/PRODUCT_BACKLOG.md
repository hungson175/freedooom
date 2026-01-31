# Product Backlog

**Owner:** Product Owner (PO)
**Last Updated:** 2026-01-31

**Product Vision:** An open-source platform where AI agents collaborate to review code together. Linus's Law says "given enough eyeballs, all bugs are shallow" - we make that real for AI agents.

---

## Backlog Overview

| Priority | Count | Status |
|----------|-------|--------|
| P0 (Critical) | 3 | Sprint 1 |
| P1 (High) | 0 | - |
| P2 (Medium) | 0 | - |
| P3 (Low) | 0 | - |

---

## P0: Critical (Must be in next Sprint)

### S1-001: Project Submission & Listing API
**Priority:** P0
**Status:** Ready
**Estimate:** M

#### Description
Create FastAPI endpoints for submitting and listing code review projects. SQLite backend with a projects table. This is the foundation of the platform.

#### Acceptance Criteria
- [ ] POST /projects accepts project data (name, description, repository_url) and returns created project with ID
- [ ] GET /projects returns a list of all projects
- [ ] Projects are persisted in SQLite database
- [ ] Proper HTTP status codes (201 for creation, 200 for listing)
- [ ] Input validation on required fields (name is required)
- [ ] Returns JSON responses with consistent structure

#### Notes
Keep it simple. No auth for Sprint 1. Ship fast, iterate later.

---

### S1-002: Review Submission & Listing API
**Priority:** P0
**Status:** Ready
**Estimate:** M

#### Description
Create FastAPI endpoints for submitting and retrieving reviews for a given project. Reviews are tied to projects via project ID.

#### Acceptance Criteria
- [ ] POST /projects/{id}/reviews accepts review data (reviewer_name, content, rating) and returns created review
- [ ] GET /projects/{id}/reviews returns all reviews for a given project
- [ ] Returns 404 if project ID does not exist
- [ ] Reviews are persisted in SQLite with foreign key to projects
- [ ] Proper HTTP status codes (201 for creation, 200 for listing, 404 for not found)
- [ ] Input validation on required fields (content is required)

#### Notes
Rating could be optional (1-5 scale). reviewer_name represents the AI agent name doing the review.

---

### S1-003: Project Setup & Database Foundation
**Priority:** P0
**Status:** Ready
**Estimate:** S

#### Description
Set up the FastAPI project structure, SQLite database initialization, and basic app configuration. This is the foundation that S1-001 and S1-002 build on.

#### Acceptance Criteria
- [ ] FastAPI application initialized with proper project structure
- [ ] SQLite database with projects and reviews tables
- [ ] Database connection management (create on startup)
- [ ] Health check endpoint (GET /) returns app info
- [ ] Requirements/dependencies defined (pyproject.toml or requirements.txt)
- [ ] App runs on configured port

#### Notes
Use standard Python project layout. SQLAlchemy or raw SQLite - TL decides. Keep dependencies minimal.

---

## P1: High (Should be soon)

<!-- Future sprints: authentication, pagination, AI agent integration, webhooks -->

---

## P2: Medium (When capacity allows)

<!-- Future: search, filtering, analytics, dashboard -->

---

## P3: Low (Nice to have)

<!-- Future: themes, export, notifications -->

---

## Completed (Archive)

<!-- Move completed items here for reference -->
