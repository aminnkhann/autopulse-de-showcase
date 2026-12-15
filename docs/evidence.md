# Engineering evidence

Reviewed **15 December 2026**. Recorded observations, documentation and test execution are distinguished below.

| Capability | Evidence and scope |
| --- | --- |
| Python ingestion and seven dataset families | Described in the private project's README; ingestion was not rerun during this documentation review |
| Docker Compose | Recording shows three running services: Airflow, API and database; API and database are labelled healthy |
| Airflow | Recording shows a successful DAG run with nine tasks: extraction, seven dataset loads and verification |
| PostgreSQL | Recording shows 47 distinct year/month keys for one passenger-car table; this is not a seven-dataset coverage check |
| FastAPI | Recording shows a structured manufacturer response with HTTP 200; it does not establish every route or authentication case |
| Power BI | Home and four analytical pages observed; five author-supplied screenshots are linked in the README |
| BI time window | Home labels January 2023–October 2026, 46 months; individual source coverage can differ |
| Backend testing and CI | Testing is documented in the private implementation; the latest returned main-branch CI run succeeded on 16 November 2026, rechecked on 15 December 2026 |
| Public synthetic example | Four standard-library unit tests pass locally; this example is independent of the private pipeline |
| Public cloud and commercial SLA | Outside the demonstrated scope |

The implementation repository remains private. Private workflow logs, production source, credentials, operational configuration and original workbooks are not copied into this showcase. Public report captures contain aggregate statistical figures attributed in [NOTICE](../NOTICE.md).

## What the review establishes

This portfolio presents a documented architecture, observed local workflow, real analytical report and a small runnable example. Captions identify the different selections and comparison limits. Repository links and image references are checked against the supplied files.

## Separate verification

A recording is not a live-system test. This review does not certify complete source reconciliation, every DAX measure, present runtime health, recovery behavior or production readiness. An interviewer can request a controlled live demonstration to examine those areas.
