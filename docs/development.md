# Development environment

## Prerequisites

- Git
- Python 3.12 (recommended; 3.13 also supported)
- Docker with Compose v2 (optional)

Run commands from the repository root. Direct build, runtime and dev dependencies are pinned in pyproject.toml. Transitive dependencies and the Docker base image digest are not locked yet.

## Local setup — Windows PowerShell

```powershell
git clone https://github.com/Yasar2019/MapleIntel.git
cd MapleIntel
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
mapleintel --check
```

If activation is restricted by policy, use `.\.venv\Scripts\python.exe -m pip install -e ".[dev]"` and `.\.venv\Scripts\python.exe -m mapleintel.main --check` instead of activation. Avoid changing organization-managed policies.

## Local setup — macOS/Linux

```bash
git clone https://github.com/Yasar2019/MapleIntel.git
cd MapleIntel
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
cp .env.example .env
mapleintel --check
```

Substitute Python 3.13 if needed. If an existing .env is present, preserve it instead of copying over it.

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| MAPLEINTEL_DATA_DIR | data | Local data path, resolved relative to the working directory |
| MAPLEINTEL_LOG_LEVEL | INFO | Logging level setting for future pipeline modules |

The process environment takes precedence over .env. Only .env.example belongs in version control. No API credentials are needed for this increment. The CLI validates settings and prints them; it does not create directories, test write permissions, retrieve data or initialize logging.

## Tests and code quality

```bash
python -m pytest
python -m ruff check src tests
python -m ruff format --check src tests
```

To apply formatting locally: `python -m ruff format src tests`. Application and test code are the initial lint scope; the older backlog utility is outside this scope. CI will be configured in US-007.

## Docker

With Docker running and .env copied from .env.example:

```bash
docker compose config
docker compose build
docker compose run --rm mapleintel
```

The image runs as a non-root user. Compose uses a named volume for /app/data, and overrides MAPLEINTEL_DATA_DIR to that container path. The service performs a configuration smoke check and exits; it is not a long-running server.

Expected CLI output:

```text
MapleIntel configuration OK
Data directory: /app/data
Log level: INFO
```

## Scope and validation

US-002 establishes the environment only. No external data is fetched. Ingestion, storage, Spark and scheduling are subsequent stories.

Package build, installation and six smoke tests passed in a local Python 3.13.5 environment using preinstalled dependencies; a clean online dependency installation, Python 3.12, Ruff and Docker execution still require verification. Compose YAML was parsed locally but Docker itself was unavailable.
