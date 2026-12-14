# Architecture overview

AutoPulse DE is a batch-oriented data product. Official monthly registration releases enter a Python processing layer; Apache Airflow coordinates ingestion and coverage checks; PostgreSQL provides persistent relational storage; FastAPI exposes authenticated read access; Power BI consumes the analytical results.

| Layer | Responsibility | Design rationale |
| --- | --- | --- |
| Source | Periodic statistical releases | Traceable official provenance |
| Ingestion | Extract and normalize workbooks | Separate source variability from downstream reporting |
| Orchestration | Schedule and verify processing | Repeatable operations and observable failures |
| Storage | Relational records and import history | Consistency and auditability |
| Serving | Filtered REST responses | Decouple consumers from direct database access |
| BI | Market-oriented reporting | Translate data into decisions |

Docker Compose supports local execution. GitHub Actions checks code, integration behavior and container builds. This is a conceptual view, not an infrastructure deployment specification. Production schemas, endpoints, configuration and source code are deliberately omitted.
