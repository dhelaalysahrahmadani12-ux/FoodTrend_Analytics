# Dashboard — Pengujian

Penanggung jawab: Sahra Salsabila H.

Jalankan dari D:\bigdata menggunakan virtual environment yang telah berhasil dipakai:

```powershell
.\.venv_foodtrend\Scripts\python.exe -m streamlit run app.py
```

Buka http://localhost:8501. Isi hasil aktual; jangan menandai lulus sebelum diuji.

| Pengujian | Hasil aktual / bukti |
|---|---|
| Halaman ikhtisar dan KPI terbuka | |
| Grafik kategori, kota, tren bulanan dan tahunan | |
| Grafik promosi | |
| Perbandingan CSV / Parquet / partitioned | |
| Perbandingan Pandas / PySpark | |
| Grafik RAM, CPU dan in-memory | |
| Filter/menu berfungsi | |
| Nilai cocok dengan CSV hasil PySpark | |
| Tidak muncul exception | |

Jika mengimpor hasil eksperimen baru, simpan backup CSV sebelumnya, periksa nama kolom yang dibaca oleh app.py, dan pindahkan hasil agregat yang relevan saja. Jangan memindahkan data mentah ke GitHub.
