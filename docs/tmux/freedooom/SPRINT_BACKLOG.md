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
**Status:** [ ] To Do | [ ] In Progress | [ ] Review | [ ] Testing | [x] Done

**Acceptance Criteria:**
- [x] FastAPI application initialized with proper project structure
- [x] SQLite database with projects and reviews tables
- [x] Database connection management (create on startup)
- [x] Health check endpoint (GET /) returns app info
- [x] Requirements/dependencies defined (pyproject.toml or requirements.txt)
- [x] App runs on configured port

**Tasks:**
- [x] TL writes spec - DONE
- [x] BE implements project structure
- [x] BE implements DB schema + connection
- [x] BE implements health check endpoint
- [x] TL code review - APPROVED
- [x] QA black-box testing - ALL PASSED

---

### S1-001: Project Submission & Listing API
**Priority:** P0
**Size:** M
**Assigned:** BE
**Blocked by:** S1-003
**Status:** [ ] To Do | [ ] In Progress | [ ] Review | [ ] Testing | [x] Done

**Acceptance Criteria:**
- [x] POST /projects accepts project data (name, description, repository_url) and returns created project with ID
- [x] GET /projects returns a list of all projects
- [x] Projects are persisted in SQLite database
- [x] Proper HTTP status codes (201 for creation, 200 for listing)
- [x] Input validation on required fields (name is required)
- [x] Returns JSON responses with consistent structure

**Tasks:**
- [x] TL writes spec - DONE
- [x] BE writes TDD tests
- [x] BE implements endpoints
- [x] TL code review - APPROVED
- [x] QA black-box testing - ALL PASSED

---

### S1-002: Review Submission & Listing API
**Priority:** P0
**Size:** M
**Assigned:** BE
**Blocked by:** S1-003
**Status:** [ ] To Do | [ ] In Progress | [ ] Review | [ ] Testing | [x] Done

**Acceptance Criteria:**
- [x] POST /projects/{id}/reviews accepts review data (reviewer_name, content, rating) and returns created review
- [x] GET /projects/{id}/reviews returns all reviews for a given project
- [x] Returns 404 if project ID does not exist
- [x] Reviews are persisted in SQLite with foreign key to projects
- [x] Proper HTTP status codes (201 for creation, 200 for listing, 404 for not found)
- [x] Input validation on required fields (content is required)

**Tasks:**
- [x] TL writes spec - DONE
- [x] BE writes TDD tests
- [x] BE implements endpoints
- [x] TL code review - APPROVED
- [x] QA black-box testing - ALL PASSED (10/10 criteria + 5 edge cases)

---

## Sprint Metrics

| Metric | Value |
|--------|-------|
| Committed Stories | 3 |
| Completed Stories | 3 |
| Velocity | - |
