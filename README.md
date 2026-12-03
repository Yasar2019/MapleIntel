# MapleIntel

Canadian Economic Intelligence & Big Data Platform

MapleIntel is an independent open-source portfolio project to make official Canadian economic statistics easier to explore, compare and analyze. It is not affiliated with the Government of Canada.

## Project status

**Sprint 1 — Foundation & data ingestion (in development).** No production pipeline, dashboard or forecasting model is available yet.

## Planned capabilities

- Economic indicators: inflation, employment, interest rates and exchange rates.
- Historical and provincial comparisons, including international merchandise trade.
- Automated ingestion, reproducible transformations and data quality checks.
- Public API and bilingual (English/French) analytics website.

## Planned architecture

Official sources → Python ingestion → Bronze (raw) → Spark/Parquet Silver (validated) → SQL Gold (analytics) → API and dashboard.

Initial development is local. Cloud infrastructure and forecasting are deferred until the core pipeline is reliable.

## Official data sources

- [Sprint 1 dataset reference](docs/data-sources.md) for source identifiers, payload formats, release schedules and attribution.
- [Statistics Canada Web Data Service](https://www.statcan.gc.ca/en/developers/wds)
- [Bank of Canada Valet API](https://www.bankofcanada.ca/valet/docs)
- [Government of Canada Open Data](https://open.canada.ca/en/open-data)

Source-specific licensing, attribution and revision policies apply to downloaded data; the software license does not relicense third-party datasets.

## Getting started

```bash
git clone https://github.com/Yasar2019/MapleIntel.git
cd MapleIntel
```

Install Python 3.12 (recommended) or 3.13. See the [development setup guide](docs/development.md) for Windows, macOS/Linux and Docker instructions.

```bash
python -m venv .venv
# Activate the virtual environment (see development guide).
python -m pip install -e ".[dev]"
mapleintel --check
python -m pytest
```

The current CLI validates configuration only. Ingestion commands will be implemented in later Sprint 1 stories.

## Development

- [Sprint 1 backlog](docs/sprint_01.md)
- [Contribution and development conventions](CONTRIBUTING.md)
- [Architecture plan](docs/architecture.md)
- [GitHub Issues](https://github.com/Yasar2019/MapleIntel/issues)

## License

MIT for project code; see [LICENSE](LICENSE). Third-party data is governed by its original terms.
