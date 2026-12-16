![AutoPulse DE — German vehicle market intelligence](assets/portfolio-banner.svg)

**From official German vehicle registration data to market intelligence.**

An independent data engineering and business intelligence project by **[Amin Heidarkhanzadeh](https://github.com/aminnkhann)**. AutoPulse DE turns recurring Excel releases into a repeatable data pipeline, an authenticated API and a Power BI report for exploring the German vehicle market.

**Python · PostgreSQL · FastAPI · Apache Airflow · Docker Compose · GitHub Actions · Power BI**

[Architecture](#architecture) · [Report](#power-bi-report) · [Engineering decisions](#engineering-decisions) · [Evidence](#evidence-and-scope) · [Try the example](#explore-the-project)

## Portfolio at a glance

- **Business value:** compare registration volumes, market composition, model performance and regional trends using consistent definitions.
- **Technical depth:** seven dataset families, recurring validation and ingestion, an authenticated API and a Power BI reporting layer.
- **Start here:** [technical case study](docs/case-study.md) · [architecture](docs/architecture.md) · [verification evidence](docs/evidence.md) · [try the independent example](examples/README.md).
- **Scope:** this public repository is a showcase, not a hosted API or distribution of the private implementation.

![AutoPulse DE report home, with navigation to four analytical pages](assets/screenshots/home.png)

## The problem and the result

Monthly registration releases contain useful market information, but comparing periods, models and regions requires repeated preparation. AutoPulse DE separates that work into ingestion, validation, storage, serving and analysis.

The result is a consistent route from official source workbooks to practical questions: how registrations changed, which models lead, how the vehicle mix differs and where registrations are concentrated.

| Area | Current scope |
| --- | --- |
| Source | Kraftfahrt-Bundesamt (KBA), monthly FZ 8 registration statistics |
| Engineering | Seven statistical dataset families; Python extraction, normalization and validation |
| Orchestration | Scheduled Airflow workflow with per-dataset tasks and coverage checks |
| Storage and serving | PostgreSQL and an authenticated FastAPI REST service |
| Reporting | Report home plus four Power BI analytical pages |
| Displayed BI window | January 2023–October 2026: 46 months, as labelled in the report |
| Regional analysis | All 16 German federal states, for types with state-level source coverage |
| Delivery | Local Docker Compose; automated tests and GitHub Actions in the private implementation |

This repository contains the public portfolio: documentation, report screenshots and an independent runnable example. Application source, operational configuration, raw workbooks and Power BI project files remain private.

## Architecture

~~~mermaid
flowchart LR
    KBA["KBA monthly Excel releases"] --> PY["Python: extract, normalize, validate"]
    PY --> DB[("PostgreSQL")]
    DB --> API["Authenticated FastAPI"]
    API --> BI["Power BI report"]
    AF["Airflow: schedule and verify"] -.-> PY
    CI["Tests and GitHub Actions"] -.-> PY
    CI -.-> API
~~~

The engineering and API environment runs on Ubuntu; the Power BI client runs on Windows. The recorded setup connects them through private Tailscale access. See the [architecture overview](docs/architecture.md) and [technical case study](docs/case-study.md).

## Power BI report

Shared year, month and vehicle-type filters connect the analytical pages. Manufacturer, model and state selections support more focused exploration.

| Page | Business question | Analytical output |
| --- | --- | --- |
| **Market Overview** | What changed in registrations? | Volume, comparable-month change, monthly trends and contributions by type |
| **Models & Manufacturers** | Which models or makers lead the selected market? | Rankings, registrations, growth, scope share and source coverage |
| **Vehicle Profiles** | What makes up the selected vehicle population? | Holder groups and vehicle mix; technical and powertrain profiles for individual types |
| **Regional Market** | Where are registrations concentrated? | State map, rankings, monthly trends and growth where comparable data exists |

All five images are actual report screenshots supplied by the author. The home and broad dashboard captures show the full displayed period; the Models & Manufacturers capture focuses on 2025 passenger cars with Volkswagen selected.

<details open>
<summary><strong>Market Overview</strong> — volume and comparable-month change</summary>

![Market Overview for all selected vehicle types, January 2023 to October 2026](assets/screenshots/market-overview.png)

Volume covers all selected months. Change metrics use months with a matching prior-year period. The displayed +0.6% is a matched-month comparison across the selected window, not a single-year growth rate.

</details>

<details>
<summary><strong>Models & Manufacturers</strong> — a Volkswagen model comparison</summary>

![Models and Manufacturers, passenger cars in 2025 with Volkswagen selected](assets/screenshots/models-manufacturers.png)

Selection: passenger cars, January–December 2025, Volkswagen. Volume and growth answer different questions: the largest model need not be the fastest-growing model.

</details>

<details>
<summary><strong>Vehicle Profiles</strong> — holder groups and vehicle mix</summary>

![Vehicle Profiles for all selected vehicle types, with holder groups and vehicle-type shares](assets/screenshots/vehicle-profiles.png)

With several types selected, the page shows vehicle mix. A single-type selection exposes the relevant technical profile. The prior-year coverage warning makes the comparison limit visible.

</details>

<details>
<summary><strong>Regional Market</strong> — state-level registrations and trends</summary>

![Regional Market with all 16 German federal states, state rankings and monthly trends](assets/screenshots/regional-market.png)

Regional and national totals use different source scopes. The report identifies types without a state breakdown and flags incomplete prior-year coverage.

</details>

Statistical source: **Kraftfahrt-Bundesamt (KBA), FZ 8**. Processing, calculations and visualization: **AutoPulse DE / Amin Heidarkhanzadeh**. Data licence: [Datenlizenz Deutschland – Namensnennung – Version 2.0](https://www.govdata.de/dl-de/by-2-0). These screenshots are derived presentations, not original KBA charts. See [NOTICE](NOTICE.md).

## Engineering decisions

- **Batch processing for a monthly source:** ingestion follows the publication cycle.
- **Repeatable imports:** normalization, validation and duplicate prevention support recurring loads.
- **An API boundary:** Power BI consumes structured results without a direct database connection.
- **Visible scope:** source coverage and comparable-month definitions accompany the analytical results.
- **Separate responsibilities:** orchestration, storage, serving and reporting each have a clear role.

The seven dataset families cover passenger cars, motorcycles, commercial vehicles, tractors, state registrations, vehicle mass bands and holder groups. They describe registrations, not factory output, sales revenue or individual owners.

## Evidence and scope

The reviewed recording shows a running three-service Docker environment, a successful nine-task Airflow run, a PostgreSQL query and an HTTP 200 API response. It also demonstrates the Power BI report. These are recorded observations, not a continuous availability or completeness guarantee.

The 46-month window describes the BI selection; coverage can differ by source table and vehicle type. The implementation includes testing and CI. The small public example below is separate from that implementation.

Read the [evidence and verification notes](docs/evidence.md), [analytics definitions](docs/analytics.md) and [recorded walkthrough guide](docs/demo.md). The demonstrated environment is private and local; public cloud hosting and commercial service guarantees are outside this showcase.

## Explore the project

| Resource | Purpose |
| --- | --- |
| [Architecture](docs/architecture.md) | Layers, responsibilities and design rationale |
| [Case study](docs/case-study.md) | Problem, approach, trade-offs and limitations |
| [Evidence](docs/evidence.md) | What was observed, documented or tested |
| [Analytics](docs/analytics.md) | Report pages, source scope and interpretation |
| [Walkthrough guide](docs/demo.md) | Recording structure and technical discussion points |
| [Independent Python example](examples/README.md) | A synthetic validation and aggregation exercise |

Run the public example using Python's standard library:

~~~bash
python -m unittest discover -s examples -v
python examples/summary.py
~~~

The example uses fictional retail observations. It is not the automotive ingestion pipeline and does not establish how the private application is implemented.

No API key, private network access or original workbook is needed to run it. Do not request or commit private deployment credentials, raw workbooks, database dumps or Power BI connection settings when sharing feedback.

## Source and contact

Official statistical source: [KBA FZ 8](https://www.kba.de/DE/Statistik/Produktkatalog/produkte/Fahrzeuge/fz8/fz8_gentab.html). AutoPulse DE is independent and is not affiliated with or endorsed by KBA. Original workbooks and record-level extracts are not distributed here; aggregate figures appear in the screenshots. See [source attribution and rights](NOTICE.md).

For a technical walkthrough, contact **[Amin Heidarkhanzadeh on GitHub](https://github.com/aminnkhann)**.
