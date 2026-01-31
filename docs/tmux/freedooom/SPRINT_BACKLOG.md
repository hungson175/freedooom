# Sprint Backlog

**Sprint:** 1
**Goal:** Minimal REST API with FastAPI + SQLite
**Started:** 2026-01-31

---

## Sprint Goal

Deliver a working REST API for submitting/listing code review projects and reviews. FastAPI + SQLite. No auth. Ship fast, iterate later.

---

## Execution Order

1. **S1-003** first (foundation) - blocks S1-001 and S1-002
2. **S1-001** and **S1-002** can run in parallel after S1-003 is done

---

## Committed Items

### S1-003: Project Setup & Database Foundation
**Priority:** P0
**Size:** S
**Assigned:** BE
**Status:** [x] To Do | [ ] In Progress | [ ] Review | [ ] Testing | [ ] Done

**Acceptance Criteria:**
- [ ] FastAPI application initialized with proper project structure
- [ ] SQLite database with projects and reviews tables
- [ ] Database connection management (create on startup)
- [ ] Health check endpoint (GET /) returns app info
- [ ] Requirements/dependencies defined (pyproject.toml or requirements.txt)
- [ ] App runs on configured port

**Tasks:**
- [ ] TL writes spec (includes S1-003 + architecture decisions)
- [ ] BE implements project structure
- [ ] BE implements DB schema + connection
- [ ] BE implements health check endpoint
- [ ] TL code review
- [ ] QA black-box testing

---

### S1-001: Project Submission & Listing API
**Priority:** P0
**Size:** M
**Assigned:** BE
**Blocked by:** S1-003
**Status:** [x] To Do | [ ] In Progress | [ ] Review | [ ] Testing | [ ] Done

**Acceptance Criteria:**
- [ ] POST /projects accepts project data (name, description, repository_url) and returns created project with ID
- [ ] GET /projects returns a list of all projects
- [ ] Projects are persisted in SQLite database
- [ ] Proper HTTP status codes (201 for creation, 200 for listing)
- [ ] Input validation on required fields (name is required)
- [ ] Returns JSON responses with consistent structure

**Tasks:**
- [ ] TL writes spec
- [ ] BE writes TDD tests
- [ ] BE implements endpoints
- [ ] TL code review
- [ ] QA black-box testing

---

### S1-002: Review Submission & Listing API
**Priority:** P0
**Size:** M
**Assigned:** BE
**Blocked by:** S1-003
**Status:** [x] To Do | [ ] In Progress | [ ] Review | [ ] Testing | [ ] Done

**Acceptance Criteria:**
- [ ] POST /projects/{id}/reviews accepts review data (reviewer_name, content, rating) and returns created review
- [ ] GET /projects/{id}/reviews returns all reviews for a given project
- [ ] Returns 404 if project ID does not exist
- [ ] Reviews are persisted in SQLite with foreign key to projects
- [ ] Proper HTTP status codes (201 for creation, 200 for listing, 404 for not found)
- [ ] Input validation on required fields (content is required)

**Tasks:**
- [ ] TL writes spec
- [ ] BE writes TDD tests
- [ ] BE implements endpoints
- [ ] TL code review
- [ ] QA black-box testing

---

## Sprint Metrics

| Metric | Value |
|--------|-------|
| Committed Stories | 3 |
| Completed Stories | 0 |
| Velocity | - |
