from pathlib import Path

import pandas as pd
import streamlit as st


DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"

st.set_page_config(page_title="Dashboard Harga Raket Padel", layout="wide")
st.title("Dashboard Harga Raket Padel")
st.caption("Analisis harga katalog dalam EUR dan daftar verifikasi sebelum meminta penawaran.")


def read_csv(filename, required_columns):
    """Tampilkan masalah pada tab terkait tanpa menghentikan seluruh dashboard."""
    path = DATA_DIR / filename
    try:
        df = pd.read_csv(path, encoding="utf-8-sig")
    except FileNotFoundError:
        st.warning(f"File belum ditemukan: data/processed/{filename}")
        return None
    except (OSError, UnicodeError, pd.errors.ParserError, pd.errors.EmptyDataError):
        st.error(f"File tidak bisa dibaca sebagai CSV: data/processed/{filename}")
        return None

    df.columns = df.columns.str.strip()
    missing = [column for column in required_columns if column not in df.columns]
    if missing:
        st.error(f"{filename} tidak memiliki kolom: {', '.join(missing)}")
        return None

    return df[list(required_columns)].copy()


def as_numbers(df, columns):
    for column in columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


def clean_text(series):
    return series.fillna("").astype(str).str.strip().replace("", "Tidak diketahui")


def eur_column(label):
    return st.column_config.NumberColumn(label, format="€%.2f")


review_tab, prices_tab, model_tab, quality_tab = st.tabs(
    ["Daftar peninjauan", "Ringkasan harga", "Evaluasi model", "Profil data"]
)

with review_tab:
    st.subheader("Raket yang perlu ditinjau")
    st.caption(
        "Daftar ini berasal dari hasil seleksi notebook. "
        "Gunakan tautan produk untuk memeriksa harga katalog; "
        "benchmark bukan harga penawaran pemasok."
    )

    shortlist = read_csv(
        "shortlist.csv",
        [
            "name", "brand", "shape", "family", "price", "benchmark",
            "gap", "price_checked", "index_url",
        ],
    )

    if shortlist is not None:
        shortlist = as_numbers(shortlist, ["price", "benchmark", "gap"])
        for column in ["name", "brand", "shape", "family"]:
            shortlist[column] = clean_text(shortlist[column])

        # Pertahankan urutan dari notebook, termasuk setelah difilter.
        shortlist.insert(0, "urutan", range(1, len(shortlist) + 1))

        if shortlist.empty:
            st.info("Notebook tidak menghasilkan produk untuk ditinjau.")
        else:
            left, middle, right = st.columns(3)
            query = left.text_input("Cari nama raket")
            brands = middle.multiselect("Merek", sorted(shortlist["brand"].unique()))
            shapes = right.multiselect("Bentuk", sorted(shortlist["shape"].unique()))

            filtered = shortlist.copy()
            if query.strip():
                filtered = filtered.loc[
                    filtered["name"].str.contains(
                        query.strip(), case=False, regex=False, na=False
                    )
                ]
            if brands:
                filtered = filtered.loc[filtered["brand"].isin(brands)]
            if shapes:
                filtered = filtered.loc[filtered["shape"].isin(shapes)]

            first, second, third = st.columns(3)
            first.metric("Total dalam shortlist", len(shortlist))
            second.metric("Produk yang tampil", len(filtered))
            third.metric(
                "Keluarga produk yang tampil",
                filtered.loc[filtered["family"] != "Tidak diketahui", "family"].nunique(),
            )

            if filtered.empty:
                st.info("Tidak ada produk yang cocok. Coba kosongkan pencarian atau filter.")
            else:
                st.dataframe(
                    filtered,
                    hide_index=True,
                    column_config={
                        "urutan": "Urutan di notebook",
                        "name": "Nama raket",
                        "brand": "Merek",
                        "shape": "Bentuk",
                        "family": "Keluarga produk",
                        "price": eur_column("Harga katalog"),
                        "benchmark": eur_column("Benchmark harga"),
                        "gap": eur_column("Selisih dari notebook"),
                        "price_checked": "Informasi cek harga",
                        "index_url": st.column_config.LinkColumn("Halaman produk"),
                    },
                )
                st.download_button(
                    "Unduh daftar hasil filter",
                    data=filtered.to_csv(index=False).encode("utf-8-sig"),
                    file_name="shortlist_padel_terfilter.csv",
                    mime="text/csv",
                )

    st.subheader("Dampak perubahan ambang peninjauan")
    st.caption("Tabel ini menampilkan skenario dari notebook, bukan hasil filter di atas.")
    scenarios = read_csv(
        "rule_sensitivity.csv",
        ["MAE multiplier", "Cutoff EUR", "Shortlisted families", "Review slots available"],
    )
    if scenarios is not None:
        st.dataframe(
            as_numbers(scenarios, scenarios.columns),
            hide_index=True,
            column_config={
                "MAE multiplier": "Pengali MAE",
                "Cutoff EUR": eur_column("Ambang peninjauan"),
                "Shortlisted families": "Keluarga yang masuk shortlist",
                "Review slots available": "Slot peninjauan tersedia",
            },
        )

with prices_tab:
    st.subheader("Harga median berdasarkan bentuk raket")
    prices = read_csv("shape_prices.csv", ["shape", "size", "median"])

    if prices is not None:
        prices = as_numbers(prices, ["size", "median"])
        prices["shape"] = clean_text(prices["shape"])
        prices = prices.sort_values("median", ascending=False)
        chart = prices.dropna(subset=["median"])
        if chart.empty:
            st.info("Belum ada median harga yang bisa ditampilkan.")
        else:
            st.bar_chart(
                chart[["shape", "median"]].rename(
                    columns={"shape": "Bentuk", "median": "Harga median (EUR)"}
                ),
                x="Bentuk",
                y="Harga median (EUR)",
            )
        st.dataframe(
            prices,
            hide_index=True,
            column_config={
                "shape": "Bentuk raket",
                "size": "Jumlah listing",
                "median": eur_column("Harga median"),
            },
        )

with model_tab:
    st.subheader("Perbandingan kesalahan model")
    metrics = read_csv(
        "model_metrics.csv",
        ["Model", "Training group-CV MAE", "Test MAE", "Test RMSE"],
    )

    if metrics is not None:
        metrics = as_numbers(metrics, ["Training group-CV MAE", "Test MAE", "Test RMSE"])
        st.caption(
            "Nilai MAE dan RMSE yang lebih kecil menunjukkan kesalahan yang lebih rendah "
            "pada metrik tersebut. Kolom validasi dan kolom uji ditampilkan terpisah."
        )
        st.dataframe(
            metrics.sort_values("Training group-CV MAE"),
            hide_index=True,
            column_config={
                "Training group-CV MAE": eur_column("MAE validasi berkelompok"),
                "Test MAE": eur_column("MAE data uji"),
                "Test RMSE": eur_column("RMSE data uji"),
            },
        )

with quality_tab:
    st.subheader("Profil dataset mentah")
    profile = read_csv("raw_profile.csv", ["column", "type", "missing", "distinct"])
    if profile is not None:
        st.dataframe(
            profile,
            hide_index=True,
            column_config={
                "column": "Kolom",
                "type": "Tipe data",
                "missing": "Nilai kosong",
                "distinct": "Nilai berbeda",
            },
        )
