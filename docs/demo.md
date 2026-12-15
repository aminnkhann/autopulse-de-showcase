# Recorded walkthrough and interview guide

A narrated walkthrough has been prepared with an edited duration of approximately **6 minutes 46 seconds**. It starts with the Power BI result, follows the engineering workflow and returns to analytics. The video itself is not attached to this repository yet.

| Approximate time | Topic |
| --- | --- |
| 0:00–0:10 | Power BI opening and project title |
| 0:10–1:29 | Problem, architecture and the private Ubuntu/Windows setup |
| 1:29–2:55 | Numbered engineering demonstration: containers, Airflow, storage and API |
| 2:55–3:07 | Transition to business intelligence |
| 3:07–4:14 | Report introduction and market overview |
| 4:14–4:59 | Models and manufacturers |
| 4:59–5:35 | Vehicle profiles |
| 5:35–6:14 | Regional market |
| 6:14–6:46 | Conclusion and closing card |

The analytical walkthrough focuses on **2025 passenger cars**; the model example selects Volkswagen. The supplied README screenshots use broader selections except for the model capture, so the numbers differ between views. Each page states its selection and comparison scope.

## Technical discussion points

- How are recurring releases normalized and validated?
- What prevents duplicate observations on repeated imports?
- How are unsuccessful or partial loads identified?
- Why does batch processing fit this publication cycle?
- How does the API separate reporting from storage?
- How are comparable months and source coverage communicated?
- Which additional checks would be required before a production deployment?

Use the [independent synthetic example](../examples/README.md) for a small runnable code discussion. It is separate from the private implementation.
