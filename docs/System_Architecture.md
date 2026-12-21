# FoodTrend Analytics — System Architecture

Penanggung jawab review integrasi: Jeremia Sipayung (branch integration).

## Alur data

```mermaid
flowchart TD
 A[Dataset CSV dari Hugging Face] --> B[Google Drive: data/raw]
 B --> C[PySpark: ingestion, EDA, cleaning]
 C --> D[ETL: join, feature engineering, filter makanan]
 D --> E[CSV / Parquet / Partitioned Parquet]
 E --> F[Benchmarking format, engine, CPU, RAM, cache]
 E --> G[Agregasi KPI, kategori, kota, tren, promosi]
 F --> H[Output benchmark CSV dan grafik]
 G --> I[Output analitik CSV dan grafik]
 H --> J[Streamlit dan Plotly]
 I --> J
```

## Kontrak antar modul

- 01: sumber train.csv, items.csv, stores.csv serta berkas tambahan di Drive.
- 02: menghasilkan backup partitioned Parquet dengan kolom id, date, store_nbr, item_nbr, family, unit_sales, promotion_status, sales_status, city, state, year, month, year_month.
- 03: membaca backup partisi dan membangun ulang format lainnya; Pandas hanya pembanding engine. Hasil baru tersimpan dalam module_runs/benchmark_run.
- 04: membaca backup partisi dan membuat data agregat; hasil baru tersimpan dalam module_runs/analytics_run.
- app.py yang telah ada pada repo membaca hasil agregat lokal. Jangan mengganti output yang aktif tanpa menguji kecocokan skema.

## Batasan dan review

Spark memakai local mode di Google Colab (bukan cluster multi-node). Waktu benchmark dan konsumsi memori bergantung pada mesin, cache, disk, dan versi library. Data penjualan merupakan proksi preferensi agregat, bukan profil konsumen individual. Catat perubahan path, versi, validasi, dan temuan aktual di Logbook.md.

## Final System Integration

Integration Lead: Jeremia Sipayung

### Integrated Modules

| Module | File |
|---|---|
| Data Engineering | notebooks/01_Data_Engineering.ipynb |
| ETL Pipeline | notebooks/02_ETL_Pipeline.ipynb |
| Performance Benchmarking | notebooks/03_Performance_Benchmarking.ipynb |
| Dashboard Analytics | notebooks/04_Dashboard_Analytics.ipynb |
| Main Pipeline | notebooks/FoodTrend_Analytics.ipynb |
| Dashboard Application | app.py |

### Integration Validation

- Python environment validated.
- Dependency validation completed.
- Application syntax compilation successful.
- Dashboard rendering issue addressed.
- All six dashboard pages displayed successfully.
- Analytics and benchmark outputs displayed successfully.
- All three interactive controls passed testing.

### Compatibility Improvement

Pandas initialization was placed before Streamlit
and Plotly imports to address the chart rendering issue.

Deprecated Streamlit width parameters were updated
without changing the dashboard design and data loader.

### System Limitations

- Dashboard uses precomputed analytical outputs.
- Resource monitoring displays recorded experiments.
- Spark processing uses local mode in Google Colab.
- Benchmark results depend on experimental conditions.
- Full pipeline reproducibility requires separate validation.

### Supporting Documentation

- docs/Logbook.md
- docs/Dashboard_Testing.md
- docs/Integration_Testing.md
