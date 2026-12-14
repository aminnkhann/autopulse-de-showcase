# AutoPulse DE

**From official vehicle registration statistics to automotive market intelligence**

An independent end-to-end Data Engineering and Business Intelligence project built by Amin ([@aminnkhann](https://github.com/aminnkhann)). AutoPulse DE turns recurring German vehicle registration releases into structured, queryable data for analytics and reporting.

> This is a public portfolio, not the production application. The implementation and operational assets are kept private to preserve future commercial options.

## Project at a glance

| Capability | Scope |
| --- | --- |
| Source | Official monthly German vehicle registration statistics (KBA FZ 8) |
| Engineering | Python batch ingestion, normalization, validation, PostgreSQL and scheduled Airflow workflows |
| Serving | Authenticated FastAPI REST service |
| Analytics | Power BI passenger-car reporting; additional analytical views are planned |
| Delivery | Docker Compose, automated tests and GitHub Actions |

The platform covers seven statistical dataset families: passenger cars, motorcycles, commercial vehicles, tractors, regional registrations, vehicle mass bands and holder groups. These are registration statistics, not factory production figures or individual-owner records.

## Architecture

```mermaid
flowchart LR
    A["Official monthly statistics"] --> B["Python batch processing"]
    B --> C[("PostgreSQL")]
    C --> D["FastAPI"]
    D --> E["Power BI"]
    F["Airflow orchestration"] -.-> B
    G["Testing and CI"] -.-> B
    G -.-> D
```

The system runs in a private local environment. Public cloud hosting, commercial subscriptions and customer-facing service guarantees are not claimed.

## Engineering highlights

- Repeatable batch ingestion with validation and duplicate prevention.
- Relational storage and filtered API responses for downstream consumers.
- Scheduled processing and coverage checks across the supported datasets.
- Automated unit and integration testing and container builds.
- A reporting layer that turns technical data into market-oriented questions.

## Portfolio resources

- [Architecture overview](docs/architecture.md)
- [Technical case study](docs/case-study.md)
- [Engineering evidence and verification status](docs/evidence.md)
- [Analytics preview](docs/analytics.md)
- [Independent synthetic coding demonstration](examples/README.md)
- [Demonstration and interview guide](docs/demo.md)

## Data source and rights

Official source: [Kraftfahrt-Bundesamt (KBA), FZ 8](https://www.kba.de/DE/Statistik/Produktkatalog/produkte/Fahrzeuge/fz8/fz8_gentab.html). AutoPulse DE is independent and is not affiliated with or endorsed by KBA.

No real source workbooks, historical records, production code, report files, or live service addresses are distributed here. Any future real-data visualization must carry the applicable source and licence attribution. See [NOTICE](NOTICE.md).

## Contact

Recruiters and technical interviewers are welcome to request a controlled walkthrough through my [GitHub profile](https://github.com/aminnkhann). The public showcase is designed to explain the engineering work without distributing the commercial implementation.

