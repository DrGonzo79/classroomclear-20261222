# Phased build prompts

1. **Pilot persistence:** Add tenant-scoped Postgres models for requests, evidence versions, decisions, and immutable audit events. Implement migration, authorization tests, export, and rollback.
2. **DPA workflow:** Add secure agreement upload, manual metadata entry, renewal dates, reviewer assignment, named parsing failures, and a no-student-PII policy.
3. **Evidence monitoring:** Fetch vendor terms on a schedule, hash/version documents, flag changes, and require human confirmation. AI extraction must include exact source spans and abstain on ambiguity.
4. **Production readiness:** Add OIDC, tenant isolation tests, rate limits, structured logs, metrics/alerts, encrypted storage, backup restore drill, retention controls, and incident runbooks.
