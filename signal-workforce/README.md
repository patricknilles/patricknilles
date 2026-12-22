# Signal Workforce — 92 utility previews

This worker packages 92 distinct deterministic specialist capabilities on a shared Cloudflare-compatible Fetch API. Twelve overlap the earlier Python calculator prototype; they are not double-counted. Together with eight previously published services, the portfolio has 100 named capability implementations, but the 92 previews have **not** been commercially deployed. No revenue, payment integration, marketplace listing, or uptime claim is made for the previews.

## Files
- [worker.mjs](worker.mjs): standalone ES module, 92 individual interactive landing pages, API preview routes, validation, catalog, OpenAPI, and agent guide.
- [preview-catalog.json](preview-catalog.json): source-level machine-readable inventory with example inputs and outputs.
- [test.mjs](test.mjs): Node 20+ test harness; run `node test.mjs`.

## Routes (after authorized deployment)
- GET / — public-facing directory (preview, noindex)
- GET /tools/{id} — interactive tool page
- POST /api/preview/{id} — JSON inputs and computed output
- GET /catalog.json — discoverable capability metadata
- GET /openapi.json — 92 documented operation contracts
- GET /llms.txt — agent guide
- GET /health — health/version check

## Validation evidence
The exact committed worker source was fetched and executed in a JavaScript environment on Dec 21, 2026 Arizona time. 92/92 computation fixtures passed, 92/92 landing-page route responses and 92/92 API preview route responses passed with simulated HTTP primitives. Five malformed/invalid inputs were correctly rejected. Catalog and OpenAPI each expose 92 unique tools. Node test harness is supplied but has not been executed in Node because the executor failed to start. Browser rendering and live deployment have not been verified.

## Deployment and commercialization
Deploy only through Patrick's authorized Sites infrastructure. Use the existing registry project or an authorized new Site, preserving its identity/access policy and existing services; place the standalone Worker at dist/server/index.js and follow the supported Sites source/version/deploy workflow. Use a staged preview first. Do not use GitHub Pages as commercial SaaS hosting. The preview is explicitly noindex and contains no network retrieval, wallet connection, secret, billing or payment authorization logic. Keep ProofRelay's existing security hold intact. Before paid production, implement audited server-side settlement and replay protection, validate the real payment quote/revenue path without unauthorized transactions, review costs and terms, enable indexing only on approved public pages, and submit only actually operational services to registries. No new fees authorized.

No external data or LLM calls are needed by these 92 deterministic utilities. They solve computations and data transformations from caller-supplied values; none should be presented as autonomous research agents, market-data feeds, or personalized legal/financial advice. Commercial demand for specific tools remains unvalidated.
