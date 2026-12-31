# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.7.0 (work in progress)

# Changelog

## 1.7.0 — work-in-progress checkpoint

- hook-integration: add bounded, fail-open worker liveness probe (`worker_available()`) with loopback host fallback (`127.0.0.1`, then `[::1]`); `localhost` is no longer probed, fixing false "worker unavailable" on hosts where it resolves to `::1` first. Probe budget capped at 1s.

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

### hook-integration (in_progress)
- Hook wrapper honors `CLAUDE_MEM_DISABLE` / `CLAUDE_MEM_DISABLE_TOOL_HOOKS`: zero-work short-circuit returning {continue:true} exit 0 before stdin read.
- Tests: backend/test_hook_wrapper.py (10 passing).

## 1.5.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

### core-infrastructure (completed)
- FastAPI backend with /health, /projects, /sessions, /observations, /context endpoints
- SQLite database with projects, sessions, observations tables and indexes
- React frontend with Vite dev server (port 3000) proxying to FastAPI (port 8000)
- End-to-end workflow: create project → create session → add observation → query context
- Tests: backend/test_main.py (2 passing), test_backend.py (integration passing)

### observer-pipeline (completed)
- Output classifier (backend/observer_pipeline.py) with 12 output classes: valid, skip, empty_request, idle, auth, quota, overflow, xml_drift, prose_salvageable, model_error, transport, prose
- Policy table mapping each class to {preserve|confirm|abort} batch decision
- Token budget enforcement with configurable limits and history truncation
- Consecutive invalid output tracking aborts after 3 with typed abort reason (drift:*, overflow:*)
- process_model_output accepts consecutive_invalid parameter for stateful tracking
- Comprehensive test coverage: backend/test_observer_pipeline.py (tests need updates for new classes)

### session-management (completed)
- Session CRUD API with project association (create, list, complete sessions)
- Session completion triggers background summarization
- Session summaries stored with files_read, files_edited, relevance_count
- New endpoint: GET /sessions/{session_id}/summary
- Context injection retrieves relevant observations for a query
- Tests: backend/test_main.py (2 passing), test_backend.py (integration passing)

hook-integration: add bounded, fail-open worker liveness probe with loopback host fallback; localhost no longer probed. 1s probe budget.. Known issues: STATUS.md.
