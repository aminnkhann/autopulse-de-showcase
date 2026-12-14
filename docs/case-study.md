# Technical case study

## Business problem
Recurring German vehicle registration releases are valuable but require repeated preparation before comparison across periods and categories. AutoPulse DE aims to make that workflow repeatable and provide a stable analytical interface.

## Engineering approach
The system separates extraction, transformation, storage, serving and reporting. Python handles source-specific preparation; PostgreSQL stores normalized records; Airflow manages scheduled work; FastAPI separates client access from persistence; Power BI supports analytical consumption.

## Design trade-offs
- Batch processing fits a monthly publication cycle better than introducing streaming solely for complexity.
- Repeatable imports and duplicate prevention matter more than maximizing ingestion throughput for this workload.
- A relational database offers explicit consistency constraints and supports filtered queries.
- An API boundary makes the reporting client independent of the database connection.
- Local containerization reduces setup differences without claiming managed-cloud availability.

## Quality and limitations
The implementation includes unit and integration testing, validation, import tracking and coverage checks. Corrected source releases and ambiguous statistical categories require careful interpretation. Passing CI does not establish that every live data period is present or that a public service is production-ready.

## Business value
Potential users include automotive analysts, market research teams and business development professionals who need consistent historical comparisons. Commercial subscriptions and production hosting remain future considerations.

## Interview discussion
Ask about repeatability, validation, source revisions, failure recovery, database constraints, API boundaries and how reporting definitions influence business interpretation. Implementation specifics can be discussed through a controlled walkthrough.
