# FoodTrend Analytics - Team Contribution Logbook

## Project Information

- Project: FoodTrend Analytics
- Course: Big Data & Distributed Computing
- Team: 5 Members
- Integration Lead: Jeremia Sipayung

## Team Contribution Records

| Date | Team Member | Branch | Actual Contribution | Result | Pull Request |
|---|---|---|---|---|---|
| 2026-12-21 | Risgni Saputri | data-engineering | Data ingestion, exploratory data analysis, schema validation and data cleaning module | Module integrated | PR #1 |
| 2026-12-21 | Dhela Alysah Rahmadani | etl-pipeline | ETL pipeline, feature engineering, data transformation and partitioned Parquet module | Module integrated | PR #2 |
| 2026-12-21 | Irgi Achmad Fahrezi | benchmarking | Performance benchmarking and resource monitoring module | Module integrated | PR #3 |
| 2026-12-21 | Sahra Salsabila H. | dashboard | Dashboard analytics module and testing documentation | Module integrated | PR #4 |
| 2026-12-21 | Jeremia Sipayung | integration | System integration, environment validation, dashboard debugging, display testing and technical documentation | Six dashboard pages successfully displayed | Pending PR |

## Module Deliverables

| Team Member | Deliverable |
|---|---|
| Risgni Saputri | notebooks/01_Data_Engineering.ipynb |
| Dhela Alysah Rahmadani | notebooks/02_ETL_Pipeline.ipynb |
| Irgi Achmad Fahrezi | notebooks/03_Performance_Benchmarking.ipynb |
| Sahra Salsabila H. | notebooks/04_Dashboard_Analytics.ipynb |
| Jeremia Sipayung | app.py and system integration documentation |

## Integration Checklist

- [x] All four team notebooks available in the repository.
- [x] Main FoodTrend Analytics notebook available.
- [x] Python environment validated.
- [x] Dependency validation completed.
- [x] Dashboard syntax compilation completed.
- [x] Dashboard rendering issue addressed.
- [x] All six dashboard pages displayed successfully.
- [x] Integration testing documented.
- [x] Interactive filter testing confirmed.
- [ ] Detailed source-data reconciliation completed.
- [x] README updated.
- [ ] Final integration pull request submitted.
- [ ] Final integration pull request reviewed and merged.
- [ ] Final repository verification completed.

## Integration Notes

The Sales Trends page initially encountered a Pandas
initialization error during Plotly chart rendering.

The integration fix initialized Pandas before Streamlit
and Plotly and updated deprecated Streamlit parameters.

Subsequent dashboard display testing successfully
rendered all six dashboard pages.

Recorded benchmark results were preserved without
modifying the original experimental values.

Detailed integration results are available in
docs/Integration_Testing.md.
