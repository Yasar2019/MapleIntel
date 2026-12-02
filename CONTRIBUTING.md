# Development conventions

## Agile workflow

Two-week sprints; plan stories and acceptance criteria before implementation. Use GitHub Issues as the source of truth and a GitHub Projects board with Backlog, In progress, In review and Done. Estimate relative effort in story points, not hours. Review and retrospect at sprint end.

## Git workflow

- `main` is the integration branch; avoid direct changes.
- Create short-lived branches, e.g. `feat/us-004-statcan-ingestion`, `fix/us-006-deduplication`, `docs/us-003-sources`.
- Use Conventional Commits, e.g. `feat(ingestion): add StatCan client`, `test(storage): cover duplicate downloads`.
- Open a pull request referencing the issue (`Closes #N` only when all acceptance criteria are fulfilled).
- Prefer squash merging after review and passing checks; delete merged branches.
- Do not commit credentials, raw data or generated artifacts. Keep small synthetic fixtures under `tests/fixtures/`.

## Definition of done

- Acceptance criteria met and documentation updated.
- Relevant automated tests pass; lint and formatting checks pass once configured.
- No known critical defects or exposed secrets.
- Pull request reviewed and merged to `main`.
- Issue and project board updated.

CI and branch protection are not configured by this documentation; CI is planned for US-007.
