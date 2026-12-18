# Padel Price Analytics

Proyek Enterprise Analytics untuk menganalisis harga katalog raket padel dalam EUR dan menentukan produk yang perlu diperiksa sebelum meminta penawaran pemasok.

## Isi Repository

- [Notebook analisis](2602092125_padel_analytics.ipynb) — kode Google Colab untuk analisis harga dan evaluasi model.
- [Kode dashboard](dashboard/app.py) — aplikasi Streamlit untuk melihat ringkasan harga, evaluasi model, dan daftar produk yang perlu ditinjau.
- `data/processed/` — lokasi file CSV hasil notebook yang dibaca oleh dashboard.

## Cara Menjalankan Dashboard

1. Pastikan lima file hasil notebook ada di `data/processed/`: `model_metrics.csv`, `raw_profile.csv`, `rule_sensitivity.csv`, `shape_prices.csv`, dan `shortlist.csv`.
2. Dari folder utama repository, instal dependensi: `python -m pip install -r requirements.txt`.
3. Jalankan aplikasi: `python -m streamlit run dashboard/app.py`.
