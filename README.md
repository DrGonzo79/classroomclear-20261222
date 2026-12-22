# ClassroomClear

Runnable prototype of a K-12 AI-tool request and privacy-triage desk. Teachers can search fictional verdicts, inspect review actions, and submit a request; district staff get a deterministic risk result. The public Pages demo is frontend-only. The FastAPI service is tested source and is **not deployed**.

## Run

- Node `26.15.1` (security floor enforced by `engines`, `.node-version`, CI and Docker)
- Python `3.13.18`; `uv 0.13.15`

```bash
npm ci
npm run typecheck && npm run test:e2e && npm run build
uv sync --frozen --directory api
uv run --directory api pytest
uv run --directory api uvicorn main:app --reload
```

The UI uses explicit fictional fixtures in `data/demo.json`. It is not legal advice, a real vendor approval list, or a place for student information.

## Product contract

The narrow paid wedge is a flat-price teacher-request queue plus DPA/status tracking for sub-5,000-student districts in mandate states. The public verdict directory is the free acquisition layer. See `docs/PRODUCT.md`, `docs/OFFICE_HOURS.md`, and `research/notes.md`.

## Verification

CI performs locked installs, TypeScript checking, Python tests, Playwright tests on desktop/mobile, npm audit, and a repo-base-path-aware static export. The multi-stage Docker image refreshes system certificates in every external base stage. `certifi>=2026.10.19` is required and the lock resolves a patched release.
