# Sprint 1 — Foundation & data ingestion

Duration: 2 weeks from kickoff. Capacity estimate: 20–25 hours. Total: 21 story points (initial estimate). Target: v0.1.0.

## Sprint goal

Retrieve official CPI, labour force, interest-rate and exchange-rate data and preserve raw payloads with auditable metadata.

## Backlog

| Story | Points |
|---|---:|
| US-001 — Initialize GitHub repository | 2 |
| US-002 — Configure development environment | 3 |
| US-003 — Research and document data sources | 2 |
| US-004 — Implement Statistics Canada ingestion | 5 |
| US-005 — Implement Bank of Canada ingestion | 3 |
| US-006 — Implement Bronze data storage | 3 |
| US-007 — Automated tests and CI pipeline | 3 |

## Acceptance criteria

### US-001 — Initialize GitHub repository (2 SP)

As a developer, I want a structured repository so that the project can be maintained professionally.

Dependencies: None.

- [ ] README documents scope, planned architecture and sources.
- [ ] Software license and .gitignore added; data terms remain separate.
- [ ] Branch, commit and PR conventions documented.
- [ ] Seven Sprint 1 issues created and GitHub Projects board configured.

### US-002 — Configure development environment (3 SP)

As a developer, I want a reproducible local environment so that development is consistent.

Dependencies: US-001.

- [ ] Python version and dependencies documented in pyproject.toml.
- [ ] Virtual environment and Docker setup documented and executable.
- [ ] Ruff configuration and .env.example added without secrets.

### US-003 — Research and document data sources (2 SP)

As a data engineer, I want to understand source schemas and update schedules before integrating data.

Dependencies: US-001.

- [ ] CPI, Labour Force Survey, policy rates and exchange rate source identifiers documented.
- [ ] Sample schema, missing-value conventions, update cadence, licensing and attribution recorded.
- [ ] Download or API access validated for each source.

### US-004 — Implement Statistics Canada ingestion (5 SP)

As a data engineer, I want to retrieve CPI and Labour Force Survey datasets automatically.

Dependencies: US-002, US-003; integrate with US-006.

- [ ] Configurable client retrieves both datasets using official endpoints.
- [ ] Timeouts, bounded retries and HTTP errors handled with clear logs.
- [ ] Raw payloads and retrieval metadata handed to Bronze storage.
- [ ] Successful and failed downloads covered by automated tests.

### US-005 — Implement Bank of Canada ingestion (3 SP)

As a data engineer, I want to retrieve policy rates and exchange rates programmatically.

Dependencies: US-002, US-003; integrate with US-006.

- [ ] Valet API client retrieves policy rates and a documented exchange-rate series.
- [ ] Date range configurable and invalid responses handled.
- [ ] Raw JSON and retrieval metadata handed to Bronze storage.
- [ ] Success and failure cases covered by automated tests.

### US-006 — Implement Bronze data storage (3 SP)

As a data engineer, I want to preserve original source files for reproducible processing.

Dependencies: US-002; coordinate interface with US-004 and US-005.

- [ ] Raw bytes stored by source, dataset and retrieval date.
- [ ] Manifest records URL, retrieval timestamp, checksum and storage path.
- [ ] Identical downloads deduplicated without overwriting historical versions.
- [ ] Storage and duplicate behavior tested.

### US-007 — Automated tests and CI pipeline (3 SP)

As a developer, I want automated checks so ingestion changes do not introduce regressions.

Dependencies: US-002, US-004, US-005, US-006.

- [ ] Pytest covers clients and storage using mocked HTTP and temporary files.
- [ ] GitHub Actions runs lint and tests on pushes and pull requests.
- [ ] CI passes on a test pull request; no live API dependency in unit tests.

## Sprint review

Demonstrate real-source ingestion, raw file storage, manifests, repeat-run deduplication, failure handling and passing CI. No Spark, dashboard or cloud deployment required.

## Retrospective

Review scope, actual effort, blockers and one improvement for Sprint 2.
