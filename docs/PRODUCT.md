# Product plan

## ICP and JTBD

Initial ICP: sub-5,000-student public districts in Ohio and Maryland with one IT/privacy owner and no enterprise governance platform. When a teacher asks to use a new AI tool, help that owner collect the right facts, identify missing DPA/data safeguards, record a defensible decision, and answer the teacher quickly.

## MVP and data model

MVP: public verdict lookup; request intake; deterministic risk triage; named actions; request queue; decision/audit export next. Core entities: `District`, `School`, `User`, `Tool`, `VendorTermsVersion`, `DPA`, `Request`, `Assessment`, `Decision`, `PolicyRequirement`, and append-only `AuditEvent`. Tool-wide evidence and district-specific decisions must remain separate.

## Architecture and AI strategy

The prototype is Next.js static export plus a FastAPI rules service sharing explicit fixtures. Production would use Next.js, FastAPI, Postgres with tenant isolation, object storage for agreements, OIDC/SAML later, and a worker that detects vendor-term changes. AI may extract candidate clauses with source spans; it never issues the final verdict. Human reviewers see deterministic rules, citations, and versioned inputs.

## Economics and validation

Flat annual tiers: $2K under 2,000 students, $4K to 5,000, $8K above that, plus a $500 policy pack. At the report's assumed 29 customers and $4K blended ACV, subscription revenue is ~$116K; halved reply rate implies roughly $60K. Validate through 25 targeted messages, 10 calls, five observed reviews, three de-identified request imports, and two paid/LOI pilots. Primary CTA: **Start a $500 mandate-readiness pilot**. Measure qualified CTA conversion, pilot payment, median time-to-decision, and repeat requests.

## Moat, risks, and roadmap

Moat can only emerge from district-specific decision history, renewal/change monitoring, and trusted templates—not generic verdict content. Risks: incumbent bundling, long procurement, legal trust, weak enforcement, stale vendor evidence, false confidence, and low outbound conversion.

- **0-30 days:** observe workflows; ship intake/decision record; secure two pilots.
- **31-60 days:** add DPA upload/versioning, audit export, state policy packs, and change notifications.
- **61-90 days:** support five live districts, measure review-time reduction, build renewal calendar and approved-tool publishing. Defer SSO, automated legal conclusions, national coverage, and student data ingestion.
