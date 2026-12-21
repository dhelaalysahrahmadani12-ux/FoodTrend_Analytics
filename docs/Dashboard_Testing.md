# FoodTrend Analytics - Dashboard Testing

## Testing Information

- Dashboard Developer: Sahra Salsabila H.
- Integration Lead: Jeremia Sipayung
- Testing Date: 21 December 2026
- Platform: Streamlit and Plotly
- Environment: Windows, Python 3.12.6

## Dashboard Testing Results

| Test | Result |
|---|---|
| Overview and KPI display | PASS |
| Food category visualization | PASS |
| Monthly sales trends | PASS |
| Yearly sales trends | PASS |
| City sales visualization | PASS |
| Promotion analysis | PASS |
| CSV and Parquet comparison | PASS |
| Pandas and PySpark comparison | PASS |
| RAM monitoring visualization | PASS |
| CPU monitoring visualization | PASS |
| In-memory computing visualization | PASS |
| Navigation across six pages | PASS |
| Category filter | PASS - 14 to 11 categories |
| Year filter | PASS - 2016 |
| City slider | PASS - 10 to 15 cities |
| Detailed CSV reconciliation | Pending confirmation |

## Issue and Resolution

An initial Pandas initialization error occurred
during Plotly chart rendering.

The integration fix initialized Pandas before
Streamlit and Plotly and updated deprecated
Streamlit width parameters.

Subsequent display testing successfully rendered
all six dashboard pages.

## Conclusion

All six dashboard pages successfully displayed
their analytical and benchmarking visualizations.

All three interactive controls passed testing.
Detailed CSV reconciliation remains pending.
