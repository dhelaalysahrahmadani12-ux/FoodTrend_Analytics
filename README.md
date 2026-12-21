
# FoodTrend Analytics

## Implementasi Scalable Data Pipeline untuk Analisis Preferensi Konsumen dan Tren Penjualan Makanan Menggunakan PySpark

Proyek Akhir Mata Kuliah Big Data & Distributed Computing

## 1. Project Overview

FoodTrend Analytics merupakan sistem analisis Big Data yang
mengimplementasikan ETL Pipeline menggunakan Apache Spark
untuk menganalisis preferensi pembelian konsumen berdasarkan
kategori produk dan tren penjualan makanan.

Proyek ini menerapkan optimasi penyimpanan Parquet,
partitioning, performance benchmarking, resource monitoring,
dan in-memory computing. Hasil pengolahan disajikan melalui
dashboard interaktif berbasis Streamlit.

## 2. Dataset

- Dataset: Corporacion Favorita Grocery Sales Forecasting
- Format: CSV
- Total ukuran dataset unduhan: 5.165,76 MB
- Jumlah catatan penjualan awal: 125.497.040
- Jumlah catatan setelah filtering makanan: 97.775.089
- Jumlah toko pada dataset sumber: 54

Sumber dataset:

https://huggingface.co/datasets/dunnowho/grocery-sales-forecasting

https://www.kaggle.com/competitions/favorita-grocery-sales-forecasting/data

Dataset mentah tidak disertakan dalam repository karena
ukurannya yang besar. Data test digunakan untuk pemeriksaan
cakupan dataset, bukan sebagai penjualan aktual.

## 3. Technologies

- Python
- Apache Spark
- PySpark
- Google Colab
- Google Drive
- Apache Parquet
- Pandas (benchmark comparison)
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Psutil
- Visual Studio Code
- Git dan GitHub

## 4. Data Pipeline

1. Data Ingestion
2. Exploratory Data Analysis
3. Schema Validation
4. Missing Value Handling
5. Duplicate Check
6. Feature Engineering
7. Broadcast Join
8. Filtering dan Aggregation
9. Parquet Storage
10. Data Partitioning
11. Performance Benchmarking
12. Resource Monitoring
13. In-Memory Computing
14. Dashboard Visualization

Seluruh transformasi dataset utama menggunakan PySpark.
Pandas digunakan sebagai pembanding pada pengujian performa.

## 5. Performance Benchmarking

Pengujian menggunakan tiga format penyimpanan:

- CSV
- Parquet
- Partitioned Parquet

| Operation | CSV (s) | Parquet (s) | Partitioned Parquet (s) |
|---|---:|---:|---:|
| Count | 64.28 | 1.55 | 0.78 |
| Filter | 171.63 | 1.13 | 0.35 |
| GroupBy | 198.86 | 15.53 | 15.26 |

Hasil pengujian menunjukkan bahwa Partitioned Parquet
memberikan waktu eksekusi terendah pada ketiga operasi
dalam konfigurasi pengujian yang digunakan.

## 6. Resource Monitoring

Resource Monitoring digunakan untuk mengukur penggunaan
RAM dan CPU sistem Google Colab selama pemrosesan data.

- Peak RAM: 2.50 GB
- Average RAM: 2.45 GB
- Peak CPU: 100%
- Average CPU: 93.72%

## 7. In-Memory Computing

| Method | Execution Time |
|---|---:|
| Non-Cache | 17.07 s |
| Cache | 27.25 s |
| Cache Preparation | 116.81 s |

Hasil pengujian menunjukkan bahwa caching tidak selalu
meningkatkan performa pada setiap kondisi pengolahan data.

## 8. Dashboard Features

- Analytics Overview
- Food Category Analytics
- Sales Trends
- City and Promotion Analysis
- Performance Benchmarking
- Resource Monitoring

Dashboard membaca hasil agregasi yang telah diproses
menggunakan PySpark, tanpa memuat seluruh dataset mentah.

## 9. Repository Structure

- .streamlit/
- data/analytics/
- data/benchmark/
- data/visualization/
- docs/
- notebooks/
- app.py
- requirements.txt
- README.md

### Project Notebooks

- [Data Engineering](notebooks/01_Data_Engineering.ipynb)
- [ETL Pipeline](notebooks/02_ETL_Pipeline.ipynb)
- [Performance Benchmarking](notebooks/03_Performance_Benchmarking.ipynb)
- [Dashboard Analytics](notebooks/04_Dashboard_Analytics.ipynb)
- [Main Pipeline](notebooks/FoodTrend_Analytics.ipynb)

### Technical Documentation

- [System Architecture](docs/System_Architecture.md)
- [Dashboard Testing](docs/Dashboard_Testing.md)
- [Integration Testing](docs/Integration_Testing.md)
- [Team Logbook](docs/Logbook.md)

## 10. How to Run

Buka terminal pada folder proyek.

Buat virtual environment:

    python -m venv .venv_foodtrend

Instal dependencies pada Windows:

    .\.venv_foodtrend\Scripts\python.exe -m pip install -r requirements.txt

Jalankan dashboard:

    .\.venv_foodtrend\Scripts\python.exe -m streamlit run app.py

Buka browser:

    http://localhost:8501

Notebook pemrosesan Big Data tersedia pada folder notebooks
dan dapat dijalankan menggunakan Google Colab.

## 11. Team Members

| No | Name | Student ID | Role |
|---|---|---|---|
| 1 | jeremia sipayung  | 241011096 | Lead Data Engineer |
| 2 | Risgni Saputri | 241011097 | Data Engineer |
| 3 | Dhela alysah rahmadani | 241011068 | ETL Developer |
| 4 | Irgi achmad fahrezi | 241011137 | Performance Analyst |
| 5 | Sahra Salsabila. H | 241011023 | Dashboard Developer |

## 12. Limitations

Dataset tidak menyediakan identitas pelanggan individual
atau harga penjualan. Preferensi konsumen dianalisis melalui
volume penjualan kategori produk, bukan perilaku pelanggan
individual atau pendapatan penjualan.

Pengujian menggunakan PySpark local mode pada Google Colab,
bukan cluster fisik multi-node.

Hasil benchmarking dipengaruhi oleh konfigurasi perangkat,
format penyimpanan, cache sistem, dan karakteristik operasi.

## 13. Conclusion

FoodTrend Analytics berhasil mengimplementasikan pipeline
pengolahan Big Data menggunakan PySpark terhadap lebih dari
97 juta catatan penjualan makanan serta menghasilkan
visualisasi dan evaluasi performa penyimpanan data.



## 14. System Integration and Testing

Integration Lead: Jeremia Sipayung

| Test | Result |
|---|---|
| Python environment | PASS |
| Dependency validation | PASS |
| Application syntax | PASS |
| Dashboard startup | PASS |
| Dashboard pages | 6/6 PASS |
| Category filter | PASS |
| Year filter | PASS |
| City slider | PASS |

Detailed source-data reconciliation and full pipeline
reproducibility require separate validation.
