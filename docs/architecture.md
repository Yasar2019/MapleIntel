# Architecture — planned

## Sprint 1 scope

```mermaid
flowchart TD
  A[Statistics Canada] --> C[Python ingestion]
  B[Bank of Canada] --> C
  C --> D[Bronze raw data and metadata]
  E[Pytest and CI] -. validates .-> C
  E -. validates .-> D
```

Source-specific clients feed a shared storage component. Preserve original bytes, source identifiers, retrieval timestamps and checksums; handle timeouts, retries and invalid responses. Store data outside version control.

## Future increments

- Silver: PySpark processing, schema and quality validation, Parquet partitioning; detailed trade data is the initial large-scale use case.
- Gold: SQL warehouse and analytical aggregates; scheduled orchestration.
- Serving: FastAPI, bilingual Next.js dashboard and optional Power BI.
- Later: Azure deployment, monitoring and backtested forecasting.

These are planned components, not implemented services. Choose processing scale after measuring source volumes and benchmark costs.
