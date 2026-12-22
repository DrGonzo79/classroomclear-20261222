# Architecture

```text
Teacher request -> validation -> deterministic triage -> reviewer checklist -> decision record
       | invalid       | missing DPA         | stale evidence        | reviewer rejects
       v               v                     v                       v
 inline error      named action          re-review status        teacher response
```

The Pages deployment is a static Next.js demo. It executes the same simple triage logic locally for interaction. FastAPI exposes `/health`, `/tools/{id}`, and `/assess` as tested, independently runnable source; it is not hosted. Production persistence would use tenant-scoped Postgres rows and append-only audit events. Inputs are bounded by Pydantic; real deployments require authentication, tenant authorization, encryption, retention rules, rate limits, structured logs, metrics for assessment failures/stale evidence, and alerts for worker lag.

Failure names: `RequestValidationError` (422, correct fields inline), `ToolNotFound` (404, offer new review), `EvidenceStale` (block approval, show last checked date), `AgreementParseFailure` (manual review queue), and `TenantAccessDenied` (403, log security event). The prototype implements the first two; the remainder are explicit production work.
