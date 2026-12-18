from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

st.set_page_config(
    page_title="Padel Price Analytics",
    page_icon="🎾",
    layout="wide",
)

st.title("Dashboard Analisis Harga Raket Padel")
st.caption("Eduardo | NIM 2602092125")
st.write(
    "Gunakan dashboard ini untuk melihat hasil analisis model, "
    "perbandingan harga median berdasarkan bentuk raket, dan daftar "
    "produk yang diprioritaskan untuk ditinjau."
)


def load_csv(filename, required_columns):
    """Baca CSV dan pastikan kolom yang dibutuhkan tersedia."""
    path = PROCESSED / filename

    if not path.exists():
        raise FileNotFoundError(f"File tidak ditemukan: data/processed/{filename}")

    frame = pd.read_csv(path)
    missing = set(required_columns) - set(frame.columns)

    if missing:
        raise ValueError(
            f"Kolom di {filename} tidak cocok. "
            f"Kolom yang belum ada: {', '.join(sorted(missing))}"
        )

    return frame


try:
    model_metrics = load_csv(
        "model_metrics.csv",
        {"Model", "Training group-CV MAE", "Test MAE", "Test RMSE"},
    )
    raw_profile = load_csv(
        "raw_profile.csv",
        {"column", "type", "missing", "distinct"},
    )
    rule_sensitivity = load_csv(
        "rule_sensitivity.csv",
        {"MAE multiplier", "Cutoff EUR", "Shortlisted families", "Review slots available"},
    )
    shape_prices = load_csv(
        "shape_prices.csv",
        {"shape", "size", "median"},
    )
    shortlist = load_csv(
        "shortlist.csv",
        {
            "name", "brand", "shape", "price", "price_checked",
            "index_url", "benchmark", "gap", "family",
        },
    )

except (FileNotFoundError, ValueError) as error:
    st.error(f"Dashboard belum dapat membaca hasil notebook: {error}")
    st.info(
        "Pastikan file hasil notebook berada di folder "
        "data/processed/ di repository GitHub."
    )
    st.stop()


# Bersihkan teks kosong agar filter dan tabel lebih mudah dibaca.
for frame in (shortlist, shape_prices):
    for column in ("brand", "shape", "name", "family"):
        if column in frame.columns:
            frame[column] = frame[column].fillna("Tidak diketahui").astype(str)


# Metrik utama
col1, col2, col3 = st.columns(3)
col1.metric("Jumlah produk dalam shortlist", len(shortlist))
col2.metric("Jumlah bentuk raket dianalisis", shape_prices["shape"].nunique())
col3.metric("Model yang dibandingkan", len(model_metrics))

tab_overview, tab_models, tab_review, tab_data = st.tabs(
    ["Ringkasan harga", "Evaluasi model", "Daftar peninjauan", "Profil data"]
)


with tab_overview:
    st.subheader("Harga median berdasarkan bentuk raket")
    st.caption(
        "Grafik ini menggunakan hasil di shape_prices.csv. "
        "Harga median bukan harga transaksi atau jaminan harga pemasok."
    )

    price_chart = shape_prices[["shape", "median"]].dropna()
    if price_chart.empty:
        st.info("Belum ada data harga median untuk ditampilkan.")
    else:
        st.bar_chart(price_chart.set_index("shape")["median"])

    st.subheader("Tabel harga berdasarkan bentuk")
    st.dataframe(
        shape_prices.sort_values("median", ascending=False),
        hide_index=True,
        use_container_width=True,
    )


with tab_models:
    st.subheader("Perbandingan performa model")
    st.caption(
        "MAE dan RMSE menunjukkan ukuran kesalahan prediksi dalam EUR. "
        "Nilai yang lebih kecil berarti kesalahan pada ukuran tersebut lebih rendah."
    )

    st.dataframe(model_metrics, hide_index=True, use_container_width=True)

    # Cari CSV analisis fitur berdasarkan kolom yang terlihat pada output Colab.
    importance_frame = None
    importance_filename = None

    for csv_path in PROCESSED.glob("*.csv"):
        try:
            candidate = pd.read_csv(csv_path)
        except Exception:
            continue

        required_importance_columns = {
            "feature",
            "MAE increase (EUR)",
            "repeat SD",
        }

        if required_importance_columns.issubset(candidate.columns):
            importance_frame = candidate
            importance_filename = csv_path.name
            break

    if importance_frame is not None:
        st.subheader("Analisis kontribusi fitur")
        st.caption(f"Sumber: {importance_filename}")
        st.dataframe(
            importance_frame.sort_values(
                "MAE increase (EUR)",
                ascending=False,
            ),
            hide_index=True,
            use_container_width=True,
        )
    else:
        st.info(
            "CSV analisis kontribusi fitur tidak ditemukan berdasarkan kolom "
            "'feature', 'MAE increase (EUR)', dan 'repeat SD'. "
            "Bagian lain dashboard tetap dapat digunakan."
        )


with tab_review:
    st.subheader("Daftar produk untuk ditinjau")
    st.write(
        "Shortlist adalah daftar untuk pemeriksaan lanjutan, bukan rekomendasi "
        "otomatis untuk membeli produk."
    )

    brands = sorted(shortlist["brand"].unique())
    shapes = sorted(shortlist["shape"].unique())

    filter_col1, filter_col2 = st.columns(2)
    selected_brands = filter_col1.multiselect("Filter merek", brands)
    selected_shapes = filter_col2.multiselect("Filter bentuk", shapes)

    view = shortlist.copy()

    if selected_brands:
        view = view[view["brand"].isin(selected_brands)]

    if selected_shapes:
        view = view[view["shape"].isin(selected_shapes)]

    st.metric("Produk yang tampil", len(view))

    display_columns = [
        "name",
        "brand",
        "shape",
        "family",
        "price",
        "benchmark",
        "gap",
        "price_checked",
        "index_url",
    ]

    if view.empty:
        st.info("Tidak ada produk yang sesuai dengan filter.")
    else:
        st.dataframe(
            view[display_columns],
            hide_index=True,
            use_container_width=True,
            column_config={
                "price": st.column_config.NumberColumn(
                    "Harga terdaftar (EUR)",
                    format="€%.2f",
                ),
                "benchmark": st.column_config.NumberColumn(
                    "Benchmark (EUR)",
                    format="€%.2f",
                ),
                "gap": st.column_config.NumberColumn(
                    "Selisih (EUR)",
                    format="€%.2f",
                ),
                "index_url": st.column_config.LinkColumn("Halaman produk"),
            },
        )

    st.subheader("Sensitivitas aturan peninjauan")
    st.caption(
        "Tabel berikut menunjukkan perubahan jumlah keluarga yang masuk "
        "shortlist pada beberapa nilai ambang."
    )
    st.dataframe(
        rule_sensitivity,
        hide_index=True,
        use_container_width=True,
    )


with tab_data:
    st.subheader("Profil dataset mentah")
    st.caption(
        "Profil ini merangkum tipe kolom, jumlah nilai kosong, "
        "dan jumlah nilai berbeda menurut hasil notebook."
    )
    st.dataframe(
        raw_profile,
        hide_index=True,
        use_container_width=True,
    )
