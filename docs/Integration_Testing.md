# FoodTrend Analytics - System Integration Testing

## 1. Integration Information

- Project: FoodTrend Analytics
- Integration Lead: Jeremia Sipayung
- Branch: integration
- Testing Date: 21 December 2026
- Environment: Windows
- Python: 3.12.6
- Dashboard: Streamlit and Plotly

## 2. Module Integration

| Module | Status |
|---|---|
| Data Engineering | Available |
| ETL Pipeline | Available |
| Performance Benchmarking | Available |
| Dashboard Analytics | Available |
| Main FoodTrend Notebook | Available |

## 3. Environment Validation

| Test | Result |
|---|---|
| Python environment | PASS |
| Dependency validation (pip check) | PASS |
| Python syntax compilation | PASS |
| Streamlit startup | PASS |
| Analytics data loading | PASS |
| Benchmark data loading | PASS |

## 4. Debugging and Compatibility Fix

During integration testing, the Sales Trends page
encountered a partially initialized pandas module error
when Plotly attempted to render a chart.

The following changes were applied:

- Initialized Pandas before Streamlit and Plotly.
- Replaced deprecated use_container_width parameters
  with width="stretch".
- Preserved the existing CSV data loading mechanism.
- Preserved dashboard design and analytical results.
- Recompiled and restarted the application.

The Sales Trends charts were successfully displayed
during subsequent testing.

## 5. Dashboard Display Testing

| Dashboard Page | Result |
|---|---|
| Overview | PASS |
| Food Categories | PASS |
| Sales Trends | PASS |
| City & Promotion | PASS |
| Performance Benchmarking | PASS |
| Resource Monitoring | PASS |

All six dashboard pages displayed their expected
visualizations during the observed testing session.

## 6. Interactive Function Testing

| Function | Result |
|---|---|
| Category selection | PASS - 14 to 11 categories |
| Year selection | PASS - 2016, net sales 251595005 |
| Number of cities slider | PASS - 10 to 15 cities |

## 7. Recorded Benchmark Results

| Operation | Partitioned Parquet Speedup |
|---|---:|
| Count | 82.22x |
| Filter | 495.85x |
| GroupBy | 13.03x |

PySpark achieved a recorded speedup of 1.44x
relative to Pandas on five million rows.

## 8. Resource Monitoring Results

| Metric | Recorded Value |
|---|---:|
| Peak RAM | 2.50 GB |
| Average RAM | 2.45 GB |
| Peak CPU | 100% |
| Average CPU | 93.72% |
| Non-Cache Execution | 17.07 s |
| Cache Execution | 27.25 s |
| Cache Preparation | 116.81 s |
| Cache Speedup | 0.63x |

Caching was slower than non-cache processing
under the recorded experimental conditions.

## 9. Integration Conclusion

The integrated dashboard successfully displayed
analytical and benchmarking outputs across all six pages.

The previously observed Sales Trends rendering error
did not recur during the subsequent display tests.

All three interactive controls passed testing.
Detailed source-data reconciliation remains pending.

Benchmark values represent recorded experiments,
not new benchmark executions during dashboard testing.
