# ============================================================
# PADEL INTELLIGENCE 2.0
# INTERACTIVE SPORT ANALYTICS DASHBOARD
#
# EDUARDO - 2602092125
# ENTERPRISE ANALYTICS - ISYS6933003
# ============================================================

from pathlib import Path
import html

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# 01. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Padel Intelligence 2.0",
    page_icon="🎾",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"

AUTHOR = "Eduardo"
NIM = "2602092125"
COURSE = "Enterprise Analytics"
COURSE_CODE = "ISYS6933003"

GITHUB = (
    "https://github.com/eduardorekso/"
    "uas-2602092125-padel-analytics"
)

NAVY = "#061728"
DARK = "#0B263D"
CARD = "#10354C"
GREEN = "#C8F749"
TEAL = "#23D9C5"
WHITE = "#FFFFFF"
GRAY = "#AFC6D7"
BLUE = "#369BFF"
ORANGE = "#FFB454"

PALETTE = [
    GREEN,
    TEAL,
    BLUE,
    ORANGE,
    "#A78BFA",
    "#FF7096",
    "#73E5FF"
]


# ============================================================
# 02. PREMIUM PADEL DESIGN
# ============================================================

st.markdown(
    """
    <style>

    .stApp {
        background:
            radial-gradient(
                circle at top right,
                #10394B 0%,
                #061728 43%
            );
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #0B263D,
            #061728
        );
        border-right: 1px solid #23536B;
    }

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #FFFFFF !important;
    }

    .brand {
        color: #C8F749;
        font-size: 26px;
        font-weight: 900;
        letter-spacing: 1px;
    }

    .brand-sub {
        color: #AFC6D7;
        font-size: 12px;
        letter-spacing: 2px;
        margin-bottom: 15px;
    }

    .hero {
        position: relative;
        overflow: hidden;
        min-height: 235px;
        padding: 35px;
        margin-bottom: 20px;
        border-radius: 24px;
        border: 1px solid #28687B;
        background: linear-gradient(
            115deg,
            #0D334D 5%,
            #0D5260 100%
        );
        box-shadow: 0 12px 35px #00000025;
    }

    .hero-content {
        position: relative;
        z-index: 2;
        width: 70%;
    }

    .hero-title {
        font-size: clamp(30px, 4.5vw, 58px);
        font-weight: 900;
        line-height: 1.08;
        letter-spacing: -1px;
        color: #C8F749;
    }

    .hero-sub {
        color: #FFFFFF;
        font-size: 18px;
        margin-top: 12px;
        font-weight: 600;
    }

    .hero-meta {
        color: #B8D8E7;
        margin-top: 18px;
        font-size: 13px;
    }

    .hero-tag {
        display: inline-block;
        color: #C8F749;
        background: #071B3266;
        border: 1px solid #C8F74966;
        border-radius: 25px;
        padding: 5px 13px;
        margin-bottom: 14px;
        font-size: 11px;
        letter-spacing: 2px;
        font-weight: bold;
    }

    .court {
        width: 160px;
        height: 270px;
        position: absolute;
        top: -13px;
        right: 8%;
        transform: rotate(18deg);
        background: #137A80;
        border: 3px solid #FFFFFFAA;
        border-radius: 4px;
        box-shadow: 0 10px 45px #00000033;
    }

    .court:before {
        content: "";
        position: absolute;
        left: 0;
        right: 0;
        top: 20%;
        height: 60%;
        border-top: 2px solid #FFFFFFAA;
        border-bottom: 2px solid #FFFFFFAA;
        background: linear-gradient(
            90deg,
            transparent 49%,
            #FFFFFFAA 49%,
            #FFFFFFAA 51%,
            transparent 51%
        );
    }

    .net {
        position: absolute;
        width: 108%;
        height: 6px;
        left: -4%;
        top: 49%;
        background: #C8F749;
        box-shadow: 0 3px 8px #00000055;
    }

    .ball {
        position: absolute;
        width: 24px;
        height: 24px;
        background: #C8F749;
        border-radius: 50%;
        box-shadow: 0 0 18px #C8F749AA;
        animation: rally 4s ease-in-out infinite;
    }

    .ball:after {
        content: "";
        position: absolute;
        top: 5px;
        left: 3px;
        height: 12px;
        width: 17px;
        border-top: 2px solid #FFFFFF;
        border-bottom: 2px solid #FFFFFF;
        border-radius: 50%;
        transform: rotate(40deg);
    }

    @keyframes rally {
        0% {
            top: 10%;
            left: 15%;
            transform: rotate(0deg);
        }

        25% {
            top: 46%;
            left: 68%;
            transform: rotate(180deg);
        }

        50% {
            top: 82%;
            left: 33%;
            transform: rotate(360deg);
        }

        75% {
            top: 45%;
            left: 10%;
            transform: rotate(540deg);
        }

        100% {
            top: 10%;
            left: 15%;
            transform: rotate(720deg);
        }
    }

    .kpi-card {
        border-radius: 18px;
        padding: 20px;
        min-height: 145px;
        margin-bottom: 12px;
        background: linear-gradient(
            135deg,
            #123950,
            #0B263D
        );
        border: 1px solid #28536B;
        border-top: 4px solid #C8F749;
        transition: transform 0.25s, box-shadow 0.25s;
    }

    .kpi-card:hover {
        transform: translateY(-5px);
        border-color: #C8F749;
        box-shadow: 0 10px 28px #C8F74918;
    }

    .kpi-label {
        font-size: 12px;
        letter-spacing: 1px;
        color: #B5CDDD;
        font-weight: 700;
    }

    .kpi-value {
        font-size: clamp(24px, 2.1vw, 35px);
        font-weight: 900;
        color: #C8F749;
        margin-top: 9px;
        overflow-wrap: anywhere;
    }

    .kpi-desc {
        color: #AFC6D7;
        font-size: 12px;
        margin-top: 7px;
    }

    .section {
        font-weight: 800;
        color: #C8F749;
        font-size: 23px;
        margin-top: 20px;
        margin-bottom: 14px;
    }

    .insight-card {
        background: #10354C;
        border-left: 5px solid #23D9C5;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
        color: #FFFFFF;
    }

    .insight-card strong {
        color: #C8F749;
    }

    .player-card {
        background: linear-gradient(
            140deg,
            #10354C,
            #0A263C
        );
        border: 1px solid #23D9C5;
        border-radius: 18px;
        min-height: 265px;
        padding: 24px;
        text-align: center;
    }

    .player-title {
        color: #C8F749;
        font-weight: 900;
        font-size: 22px;
    }

    .player-price {
        color: #FFFFFF;
        font-weight: 900;
        font-size: 32px;
        margin-top: 18px;
    }

    .versus {
        font-size: 38px;
        font-weight: 900;
        text-align: center;
        color: #C8F749;
        padding-top: 90px;
    }

    .stDownloadButton > button {
        background-color: #C8F749;
        color: #061728;
        font-weight: 800;
        border-radius: 10px;
        border: none;
    }

    .stDownloadButton > button:hover {
        background-color: #23D9C5;
        color: #061728;
    }

    .footer {
        margin-top: 40px;
        padding: 20px;
        text-align: center;
        color: #AFC6D7;
        font-size: 12px;
        border-top: 1px solid #28536B;
    }

    @media(max-width: 700px) {
        .court {
            opacity: 0.20;
            right: -30px;
        }

        .hero-content {
            width: 100%;
        }

        .hero {
            padding: 23px;
        }

        .versus {
            padding-top: 8px;
        }
    }

    @media(prefers-reduced-motion: reduce) {
        .ball {
            animation: none;
            top: 25%;
            left: 25%;
        }

        .kpi-card {
            transition: none;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 03. HELPER FUNCTIONS
# ============================================================

def esc(value):
    return html.escape(str(value), quote=True)


def euro(value):
    if pd.isna(value):
        return "N/A"
    return f"€{value:,.2f}"


def count(value):
    return f"{int(value):,}"


def section(title):
    st.markdown(
        f'<div class="section">{esc(title)}</div>',
        unsafe_allow_html=True
    )


def kpi(label, value, description=""):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{esc(label)}</div>
            <div class="kpi-value">{esc(value)}</div>
            <div class="kpi-desc">{esc(description)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def insight(title, description):
    st.markdown(
        f"""
        <div class="insight-card">
            <strong>{esc(title)}</strong>
            <br><br>
            {esc(description)}
        </div>
        """,
        unsafe_allow_html=True
    )


def hero(title, subtitle):
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-content">
                <div class="hero-tag">
                    ENTERPRISE ANALYTICS
                </div>
                <div class="hero-title">
                    {esc(title)}
                </div>
                <div class="hero-sub">
                    {esc(subtitle)}
                </div>
                <div class="hero-meta">
                    EDUARDO • 2602092125 • ISYS6933003
                </div>
            </div>
            <div class="court">
                <div class="net"></div>
                <div class="ball"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def chart(fig, height=410, key=None):

    fig.update_layout(
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            color=WHITE,
            family="Arial",
            size=13
        ),
        title_font=dict(
            color=WHITE,
            size=17
        ),
        margin=dict(l=25, r=25, t=65, b=35),
        height=height,
        legend=dict(
            font=dict(color=WHITE),
            bgcolor="rgba(0,0,0,0)"
        ),
        hoverlabel=dict(
            bgcolor=DARK,
            font_color=WHITE
        )
    )

    fig.update_xaxes(
        gridcolor="#29526A",
        zerolinecolor="#46718A"
    )

    fig.update_yaxes(
        gridcolor="#29526A",
        zerolinecolor="#46718A"
    )

    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        key=key,
        config={
            "displaylogo": False,
            "scrollZoom": False
        }
    )


def download(df, filename, key):

    exported = df.copy()

    for col in exported.select_dtypes(
        include=["object", "string"]
    ).columns:
        exported[col] = exported[col].map(
            lambda x: (
                "'" + x
                if isinstance(x, str)
                and x.lstrip().startswith(
                    ("=", "+", "-", "@")
                )
                else x
            )
        )

    content = exported.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download CSV",
        data=content,
        file_name=filename,
        mime="text/csv",
        key=key,
        on_click="ignore"
    )


@st.cache_data(show_spinner=False)
def read_csv_cached(path, modified):
    return pd.read_csv(path, encoding="utf-8-sig")


def load(filename, required=None, optional=False):

    path = DATA / filename

    if not path.is_file():
        if optional:
            return pd.DataFrame()

        st.error(f"File tidak ditemukan: {filename}")
        st.code(str(path))
        st.stop()

    try:
        df = read_csv_cached(
            str(path),
            path.stat().st_mtime_ns
        ).copy()
    except Exception as error:
        if optional:
            st.warning(f"{filename}: {error}")
            return pd.DataFrame()

        st.error(f"Gagal membaca {filename}: {error}")
        st.stop()

    df.columns = df.columns.str.strip()

    if required:
        missing = set(required) - set(df.columns)

        if missing:
            st.error(
                f"Kolom {filename} tidak lengkap: "
                + ", ".join(sorted(missing))
            )
            st.stop()

    return df


def numeric(df, columns):
    result = df.copy()

    for col in columns:
        if col in result.columns:
            result[col] = pd.to_numeric(
                result[col],
                errors="coerce"
            ).replace(
                [np.inf, -np.inf],
                np.nan
            )

    return result


# ============================================================
# 04. LOAD ORIGINAL COLAB OUTPUT
# ============================================================

CV = "Training group-CV MAE"

products = load(
    "benchmarks.csv",
    [
        "name", "brand", "shape",
        "price", "benchmark", "gap",
        "family", "shortlisted"
    ]
)

metrics = load(
    "model_metrics.csv",
    [
        "Model", CV,
        "Test MAE", "Test RMSE"
    ]
)

drivers = load(
    "forest_drivers.csv",
    optional=True
)

scenarios = load(
    "rule_sensitivity.csv",
    optional=True
)

insights = load(
    "business_insights.csv",
    optional=True
)

products = numeric(
    products,
    ["price", "benchmark", "gap"]
)

metrics = numeric(
    metrics,
    [CV, "Test MAE", "Test RMSE"]
)

invalid = (
    products[
        ["price", "benchmark", "gap"]
    ].isna().any(axis=1)
    | products["price"].le(0)
    | products["family"].isna()
)

if invalid.any():
    st.error(
        f"Ada {int(invalid.sum())} baris benchmark "
        "yang tidak valid. Jalankan ulang notebook."
    )
    st.stop()

if products.empty:
    st.error("Data benchmark kosong.")
    st.stop()

if not np.allclose(
    products["benchmark"] - products["price"],
    products["gap"],
    atol=0.01
):
    st.error(
        "Nilai gap tidak sesuai benchmark dikurangi harga."
    )
    st.stop()

for col in ["name", "brand", "shape"]:
    products[col] = (
        products[col]
        .fillna("unknown")
        .astype(str)
        .str.strip()
    )

status = (
    products["shortlisted"]
    .astype(str)
    .str.lower()
    .str.strip()
)

if not status.isin(
    ["true", "false", "1", "0"]
).all():
    st.error("Format kolom shortlisted tidak valid.")
    st.stop()

products["shortlisted"] = status.isin(
    ["true", "1"]
)

if (
    metrics.empty
    or metrics[[CV, "Test MAE", "Test RMSE"]]
    .isna().any().any()
    or metrics[[CV, "Test MAE", "Test RMSE"]]
    .lt(0).any().any()
):
    st.error("Metrik model tidak lengkap atau tidak valid.")
    st.stop()

expected_models = {
    "Median baseline",
    "Random forest"
}

if (
    set(metrics["Model"]) != expected_models
    or metrics["Model"].duplicated().any()
):
    st.error(
        "Model tidak sesuai dengan notebook asli."
    )
    st.stop()

metrics = metrics.sort_values(
    CV,
    kind="stable"
).reset_index(drop=True)

winner = metrics.iloc[0]["Model"]
threshold = float(metrics.iloc[0][CV])
test_mae = float(metrics.iloc[0]["Test MAE"])
test_rmse = float(metrics.iloc[0]["Test RMSE"])

shortlist = products[
    products["shortlisted"]
].sort_values(
    "gap",
    ascending=False
).copy()

if winner == "Median baseline" and not shortlist.empty:
    st.error(
        "Shortlist tidak sesuai aturan baseline. "
        "Periksa kembali hasil ekspor notebook."
    )
    st.stop()

if (
    shortlist["family"].duplicated().any()
    or shortlist["gap"].le(threshold).any()
):
    st.error(
        "Shortlist tidak sesuai aturan ambang "
        "atau memiliki keluarga produk yang berulang."
    )
    st.stop()


# ============================================================
# 05. SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand">🎾 PADEL IQ</div>
        <div class="brand-sub">
            INTELLIGENCE 2.0
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    menu = st.radio(
        "NAVIGATION",
        [
            "🏠 Home Court",
            "🎾 Racket Explorer",
            "🆚 Head to Head",
            "📊 Price Analytics",
            "🤖 Machine Learning",
            "🏆 Product Shortlist",
            "🎮 Decision Simulator",
            "💡 Business Insights",
            "📥 Download Center",
            "👤 About Project"
        ]
    )

    st.divider()

    st.caption("CATALOGUE OVERVIEW")

    st.metric(
        "Total Raket",
        count(len(products))
    )

    st.metric(
        "Total Merek",
        count(
            products.loc[
                products["brand"] != "unknown",
                "brand"
            ].nunique()
        )
    )

    st.caption("SELECTED MODEL")
    st.success(winner)

    st.divider()

    st.write("**Eduardo**")
    st.caption("2602092125")
    st.caption("Enterprise Analytics")
    st.caption("ISYS6933003")

    st.link_button(
        "Buka GitHub",
        GITHUB,
        width="stretch"
    )


# ============================================================
# 06. INTERACTIVE FILTERS
# ============================================================

def reset_filters():
    for key in [
        "brand_filter",
        "shape_filter",
        "price_filter",
        "search_filter"
    ]:
        st.session_state.pop(key, None)


def filter_products():

    with st.expander(
        "🎛️ Filter Katalog Raket",
        expanded=True
    ):

        a, b, c = st.columns(3)

        with a:

            brands = st.multiselect(
                "Merek Raket",
                sorted(products["brand"].unique()),
                key="brand_filter",
                placeholder="Semua merek"
            )

        with b:

            shapes = st.multiselect(
                "Bentuk Raket",
                sorted(products["shape"].unique()),
                key="shape_filter",
                placeholder="Semua bentuk"
            )

        with c:

            search = st.text_input(
                "Cari Nama Raket",
                key="search_filter",
                placeholder="Masukkan nama produk"
            )

        low = float(products["price"].min())
        high = float(products["price"].max())

        if high > low:

            price_range = st.slider(
                "Rentang Harga (EUR)",
                min_value=low,
                max_value=high,
                value=(low, high),
                step=0.01,
                key="price_filter"
            )

        else:
            price_range = (low, high)

        st.button(
            "Reset Filter",
            on_click=reset_filters
        )

    df = products.copy()

    if brands:
        df = df[df["brand"].isin(brands)]

    if shapes:
        df = df[df["shape"].isin(shapes)]

    if search.strip():
        df = df[
            df["name"].str.contains(
                search.strip(),
                case=False,
                regex=False,
                na=False
            )
        ]

    df = df[
        df["price"].between(*price_range)
    ].copy()

    st.caption(
        f"Menampilkan {len(df):,} dari "
        f"{len(products):,} raket."
    )

    if df.empty:
        st.warning(
            "Tidak ada raket yang sesuai. "
            "Silakan ubah atau reset filter."
        )
        st.stop()

    return df


# ============================================================
# 07. HOME COURT
# ============================================================

if menu == "🏠 Home Court":

    hero(
        "PADEL INTELLIGENCE",
        "Smart Pricing • Better Decisions"
    )

    df = filter_products()

    a, b, c, d = st.columns(4)

    with a:
        kpi(
            "🎾 TOTAL RAKET",
            count(len(df)),
            "Sesuai filter aktif"
        )

    with b:
        kpi(
            "💰 MEDIAN HARGA",
            euro(df["price"].median()),
            "Harga katalog EUR"
        )

    with c:
        kpi(
            "🏆 SHORTLIST",
            count(df["shortlisted"].sum()),
            "Prioritas global dalam filter"
        )

    with d:
        kpi(
            "🤖 TEST MAE",
            euro(test_mae),
            "Evaluasi model global"
        )

    section("01 / Market Overview")

    left, right = st.columns(2)

    with left:

        brand_summary = (
            df.groupby("brand")["price"]
            .median()
            .nlargest(10)
            .sort_values()
            .reset_index()
        )

        fig = px.bar(
            brand_summary,
            x="price",
            y="brand",
            orientation="h",
            title="Top 10 Median Harga Merek",
            color="price",
            color_continuous_scale=[
                "#168B91",
                GREEN
            ],
            labels={
                "price": "Median EUR",
                "brand": "Merek"
            }
        )

        fig.update_layout(
            coloraxis_showscale=False
        )

        chart(fig)

    with right:

        shape_summary = (
            df["shape"]
            .value_counts()
            .rename_axis("shape")
            .reset_index(name="total")
        )

        fig = px.pie(
            shape_summary,
            names="shape",
            values="total",
            hole=0.62,
            title="Komposisi Bentuk Raket",
            color_discrete_sequence=PALETTE
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        chart(fig)

    section("02 / Price Benchmark")

    fig = px.scatter(
        df,
        x="price",
        y="benchmark",
        color="shape",
        hover_name="name",
        hover_data=[
            "brand",
            "gap",
            "family",
            "shortlisted"
        ],
        title="Harga Katalog vs Benchmark",
        color_discrete_sequence=PALETTE,
        labels={
            "price": "Harga Katalog (EUR)",
            "benchmark": "Benchmark (EUR)",
            "shape": "Bentuk"
        }
    )

    low = min(
        df["price"].min(),
        df["benchmark"].min()
    )

    high = max(
        df["price"].max(),
        df["benchmark"].max()
    )

    fig.add_trace(
        go.Scatter(
            x=[low, high],
            y=[low, high],
            mode="lines",
            line=dict(
                dash="dash",
                color=WHITE
            ),
            name="Harga = Benchmark"
        )
    )

    chart(fig, 470)

    insight(
        "Cara membaca grafik",
        "Titik di atas garis menunjukkan harga katalog "
        "lebih rendah dari estimasi benchmark. "
        "Kondisi tersebut belum membuktikan adanya "
        "keuntungan atau penghematan."
    )


# ============================================================
# 08. RACKET EXPLORER
# ============================================================

elif menu == "🎾 Racket Explorer":

    hero(
        "RACKET EXPLORER",
        "Temukan dan analisis raket berdasarkan kebutuhan"
    )

    df = filter_products()

    sort_by = st.selectbox(
        "Urutkan berdasarkan",
        [
            "Harga termurah",
            "Harga termahal",
            "Gap terbesar",
            "Nama produk"
        ]
    )

    sort_options = {
        "Harga termurah": ("price", True),
        "Harga termahal": ("price", False),
        "Gap terbesar": ("gap", False),
        "Nama produk": ("name", True)
    }

    column, ascending = sort_options[sort_by]

    df = df.sort_values(
        column,
        ascending=ascending
    )

    a, b, c = st.columns(3)

    with a:
        kpi(
            "HARGA TERENDAH",
            euro(df["price"].min())
        )

    with b:
        kpi(
            "HARGA TERTINGGI",
            euro(df["price"].max())
        )

    with c:
        kpi(
            "RATA-RATA HARGA",
            euro(df["price"].mean())
        )

    section("Featured Rackets")

    display_count = st.select_slider(
        "Jumlah kartu produk",
        options=[3, 6, 9, 12],
        value=6
    )

    cols = st.columns(3)

    for i, (_, row) in enumerate(
        df.head(display_count).iterrows()
    ):

        with cols[i % 3]:

            label = (
                "PRIORITAS"
                if row["shortlisted"]
                else "KATALOG"
            )

            st.markdown(
                f"""
                <div class="player-card">
                    <div style="font-size:38px">🎾</div>
                    <div class="player-title">
                        {esc(row["brand"].upper())}
                    </div>
                    <div>{esc(row["name"])}</div>
                    <div class="player-price">
                        {euro(row["price"])}
                    </div>
                    <div>
                        Shape: {esc(row["shape"])}
                    </div>
                    <div>
                        Benchmark: {euro(row["benchmark"])}
                    </div>
                    <div style="color:#23D9C5">
                        {label}
                    </div>
                </div>
                <br>
                """,
                unsafe_allow_html=True
            )

    section("Catalogue Data")

    st.dataframe(
        df[
            [
                "name", "brand", "shape",
                "price", "benchmark",
                "gap", "shortlisted"
            ]
        ],
        width="stretch",
        hide_index=True
    )

    download(
        df,
        "filtered_rackets.csv",
        "explorer_export"
    )


# ============================================================
# 09. HEAD TO HEAD
# ============================================================

elif menu == "🆚 Head to Head":

    hero(
        "HEAD TO HEAD",
        "Bandingkan dua raket secara langsung"
    )

    if len(products) < 2:
        st.warning(
            "Dibutuhkan minimal dua produk."
        )
        st.stop()

    choices = products.index.tolist()

    def option_label(idx):
        row = products.loc[idx]
        return (
            f"{row['name']} | "
            f"{row['brand']} | "
            f"{euro(row['price'])} | #{idx + 1}"
        )

    left, right = st.columns(2)

    with left:
        idx_a = st.selectbox(
            "🎾 Raket A",
            choices,
            format_func=option_label
        )

    with right:
        idx_b = st.selectbox(
            "🎾 Raket B",
            [i for i in choices if i != idx_a],
            format_func=option_label
        )

    racket_a = products.loc[idx_a]
    racket_b = products.loc[idx_b]

    def player(row, title):

        st.markdown(
            f"""
            <div class="player-card">
                <div style="font-size:40px">🎾</div>
                <div class="player-title">
                    {esc(title)}
                </div>
                <b>{esc(row["name"])}</b>
                <div class="player-price">
                    {euro(row["price"])}
                </div>
                <br>
                Merek: {esc(row["brand"])}
                <br>
                Bentuk: {esc(row["shape"])}
                <br>
                Benchmark: {euro(row["benchmark"])}
                <br>
                Gap: {euro(row["gap"])}
            </div>
            """,
            unsafe_allow_html=True
        )

    a, mid, b = st.columns([5, 1, 5])

    with a:
        player(racket_a, "RAKET A")

    with mid:
        st.markdown(
            '<div class="versus">VS</div>',
            unsafe_allow_html=True
        )

    with b:
        player(racket_b, "RAKET B")

    section("Match Statistics")

    fig = go.Figure()

    categories = [
        "Harga Katalog",
        "Benchmark",
        "Price Gap"
    ]

    for label, row, color in [
        ("Raket A", racket_a, GREEN),
        ("Raket B", racket_b, TEAL)
    ]:

        fig.add_trace(
            go.Bar(
                name=label,
                x=categories,
                y=[
                    row["price"],
                    row["benchmark"],
                    row["gap"]
                ],
                marker_color=color,
                texttemplate="€%{y:.2f}",
                textposition="auto"
            )
        )

    fig.update_layout(
        barmode="group",
        title="Perbandingan Harga dan Benchmark",
        yaxis_title="EUR"
    )

    chart(fig, 440)

    difference = abs(
        racket_a["price"] - racket_b["price"]
    )

    if np.isclose(
        racket_a["price"],
        racket_b["price"]
    ):
        conclusion = (
            "Kedua raket memiliki harga katalog yang sama."
        )
    else:
        cheaper = (
            "Raket A"
            if racket_a["price"] < racket_b["price"]
            else "Raket B"
        )

        conclusion = (
            f"{cheaper} lebih murah sebesar "
            f"{euro(difference)}."
        )

    insight(
        "Hasil Perbandingan",
        conclusion
        + " Harga lebih rendah tidak otomatis berarti "
        "kualitas lebih baik atau lebih layak dibeli."
    )


# ============================================================
# 10. PRICE ANALYTICS
# ============================================================

elif menu == "📊 Price Analytics":

    hero(
        "PRICE ANALYTICS",
        "Descriptive Analytics • Market Distribution"
    )

    df = filter_products()

    group = st.radio(
        "Analisis berdasarkan",
        ["brand", "shape"],
        format_func=lambda x: (
            "Merek" if x == "brand" else "Bentuk"
        ),
        horizontal=True
    )

    minimum = st.slider(
        "Minimum jumlah produk per kategori",
        min_value=1,
        max_value=20,
        value=3
    )

    summary = (
        df.groupby(group)["price"]
        .agg(
            Total="size",
            Median="median",
            Average="mean",
            Minimum="min",
            Maximum="max"
        )
        .reset_index()
    )

    summary = summary[
        summary["Total"] >= minimum
    ].sort_values(
        "Median",
        ascending=False
    )

    a, b = st.columns(2)

    with a:

        fig = px.histogram(
            df,
            x="price",
            nbins=25,
            title="Distribusi Harga Raket",
            color_discrete_sequence=[GREEN],
            labels={
                "price": "Harga EUR"
            }
        )

        fig.update_layout(
            yaxis_title="Jumlah Raket"
        )

        chart(fig)

    with b:

        if not summary.empty:

            fig = px.bar(
                summary.head(15),
                x=group,
                y="Median",
                color="Median",
                title="Median Harga per Kategori",
                color_continuous_scale=[
                    TEAL,
                    GREEN
                ],
                hover_data=[
                    "Total",
                    "Average",
                    "Minimum",
                    "Maximum"
                ]
            )

            fig.update_layout(
                coloraxis_showscale=False
            )

            chart(fig)

        else:
            st.info(
                "Tidak ada kategori yang memenuhi "
                "minimum jumlah produk."
            )

    if not summary.empty:

        selected = summary[group].head(15)

        boxdata = df[
            df[group].isin(selected)
        ]

        fig = px.box(
            boxdata,
            x=group,
            y="price",
            color=group,
            points="outliers",
            title="Sebaran Harga dan Outlier",
            color_discrete_sequence=PALETTE,
            labels={
                "price": "Harga EUR"
            }
        )

        fig.update_layout(showlegend=False)

        chart(fig, 460)

    section("Statistical Summary")

    st.dataframe(
        summary.round(2),
        width="stretch",
        hide_index=True
    )

    download(
        summary,
        "price_summary.csv",
        "summary_export"
    )


# ============================================================
# 11. MACHINE LEARNING
# ============================================================

elif menu == "🤖 Machine Learning":

    hero(
        "MACHINE LEARNING",
        "Predictive Analytics • Model Performance"
    )

    a, b, c = st.columns(3)

    with a:
        kpi(
            "SELECTED MODEL",
            winner,
            "Training group-CV MAE terendah"
        )

    with b:
        kpi(
            "TEST MAE",
            euro(test_mae),
            "Mean Absolute Error"
        )

    with c:
        kpi(
            "TEST RMSE",
            euro(test_rmse),
            "Root Mean Squared Error"
        )

    section("Model Performance Comparison")

    long_metrics = metrics.melt(
        id_vars="Model",
        value_vars=[
            CV,
            "Test MAE",
            "Test RMSE"
        ],
        var_name="Metric",
        value_name="Error"
    )

    fig = px.bar(
        long_metrics,
        x="Model",
        y="Error",
        color="Metric",
        barmode="group",
        title="Model Evaluation — Lower is Better",
        color_discrete_sequence=[
            GREEN,
            TEAL,
            BLUE
        ],
        labels={
            "Error": "Error (EUR)"
        }
    )

    chart(fig, 450)

    st.dataframe(
        metrics.round(2),
        width="stretch",
        hide_index=True
    )

    baseline = float(
        metrics.loc[
            metrics["Model"] == "Median baseline",
            "Test MAE"
        ].iloc[0]
    )

    forest = float(
        metrics.loc[
            metrics["Model"] == "Random forest",
            "Test MAE"
        ].iloc[0]
    )

    if baseline > 0:

        improvement = (
            (baseline - forest) / baseline
        ) * 100

        label = (
            "lebih rendah"
            if improvement >= 0
            else "lebih tinggi"
        )

        insight(
            "Model Evaluation Insight",
            f"Test MAE Random Forest "
            f"{abs(improvement):.2f}% {label} "
            "dibandingkan Median Baseline. "
            "Pemilihan model tetap berdasarkan "
            "validasi training berkelompok."
        )

    section("Feature Importance")

    required_drivers = {
        "feature",
        "MAE increase (EUR)"
    }

    if required_drivers.issubset(drivers.columns):

        driver_data = numeric(
            drivers,
            ["MAE increase (EUR)"]
        ).dropna(
            subset=["MAE increase (EUR)"]
        ).sort_values(
            "MAE increase (EUR)"
        )

        if not driver_data.empty:

            fig = px.bar(
                driver_data,
                x="MAE increase (EUR)",
                y="feature",
                orientation="h",
                color="MAE increase (EUR)",
                color_continuous_scale=[
                    TEAL,
                    GREEN
                ],
                title="Random Forest Permutation Importance"
            )

            chart(fig)

            st.caption(
                "Nilai menunjukkan perubahan MAE ketika "
                "sebuah fitur diacak. Bukan bukti sebab akibat."
            )

    else:
        st.info(
            "Data forest_drivers.csv belum tersedia."
        )

    if winner == "Median baseline":
        st.warning(
            "Baseline terpilih. Feature importance "
            "Random Forest hanya untuk diagnostik."
        )

    with st.expander("Metodologi Machine Learning"):

        st.markdown(
            """
            - Target: harga katalog EUR.
            - Baseline: median harga training.
            - Model pembanding: Random Forest.
            - Pemisahan berdasarkan keluarga produk.
            - Evaluasi menggunakan GroupKFold.
            - Pemilihan berdasarkan training CV MAE.
            - Test MAE dan RMSE untuk evaluasi akhir.
            - Keluarga produk merupakan pendekatan dari nama.
            """
        )


# ============================================================
# 12. PRODUCT SHORTLIST
# ============================================================

elif menu == "🏆 Product Shortlist":

    hero(
        "PRODUCT SHORTLIST",
        "Prioritas pemeriksaan produk oleh tim purchasing"
    )

    total = len(products)
    selected = len(shortlist)

    a, b, c = st.columns(3)

    with a:
        kpi(
            "TOTAL CATALOGUE",
            count(total)
        )

    with b:
        kpi(
            "PRIORITY REVIEW",
            count(selected)
        )

    with c:
        kpi(
            "REVIEW SHARE",
            f"{100 * selected / total:.2f}%"
        )

    if shortlist.empty:

        if winner == "Median baseline":
            st.warning(
                "Baseline terpilih. Rekomendasi "
                "otomatis dinonaktifkan."
            )
        else:
            st.info(
                "Tidak ada produk yang memenuhi "
                "ambang prioritas."
            )

    else:

        section("Top Priority Rackets")

        preview = shortlist.head(10).copy()

        preview["label"] = [
            f"#{i + 1} {name}"
            for i, name in enumerate(
                preview["name"]
            )
        ]

        fig = px.bar(
            preview.sort_values("gap"),
            x="gap",
            y="label",
            orientation="h",
            color="gap",
            color_continuous_scale=[
                TEAL,
                GREEN
            ],
            title="Price Gap Terbesar",
            hover_data=[
                "brand",
                "price",
                "benchmark"
            ],
            labels={
                "gap": "Gap EUR",
                "label": "Produk"
            }
        )

        chart(fig, 480)

        section("Supplier Verification Queue")

        st.dataframe(
            shortlist.round(2),
            width="stretch",
            hide_index=True
        )

        first = shortlist.iloc[0]

        insight(
            "Prioritas Pertama",
            f"{first['name']} memiliki harga "
            f"{euro(first['price'])}, benchmark "
            f"{euro(first['benchmark'])}, dan selisih "
            f"{euro(first['gap'])}. "
            "Periksa harga aktual, stok, kondisi "
            "dan penawaran pemasok."
        )

        download(
            shortlist,
            "priority_shortlist.csv",
            "download_shortlist"
        )

    st.info(
        "Shortlist merupakan prioritas verifikasi, "
        "bukan keputusan pembelian otomatis."
    )


# ============================================================
# 13. INTERACTIVE DECISION SIMULATOR
# ============================================================

elif menu == "🎮 Decision Simulator":

    hero(
        "DECISION SIMULATOR",
        "Ubah strategi pemeriksaan dan lihat dampaknya"
    )

    section("01 / Simulation Control")

    left, right = st.columns(2)

    with left:

        multiplier = st.slider(
            "Threshold Multiplier (× MAE)",
            min_value=0.0,
            max_value=3.0,
            value=1.0,
            step=0.1
        )

    with right:

        capacity = st.slider(
            "Kapasitas Pemeriksaan",
            min_value=1,
            max_value=50,
            value=10
        )

    cutoff = threshold * multiplier

    def select_candidates(mult, cap):

        if winner == "Median baseline":
            return products.iloc[:0].copy()

        result = (
            products.loc[
                products["gap"] > threshold * mult
            ]
            .sort_values(
                ["gap", "name"],
                ascending=[False, True],
                kind="stable"
            )
            .drop_duplicates("family")
            .head(cap)
            .copy()
        )

        return result

    simulation = select_candidates(
        multiplier,
        capacity
    )

    selected = len(simulation)
    available = len(products)

    section("02 / Simulation Results")

    a, b, c, d = st.columns(4)

    with a:
        kpi(
            "THRESHOLD",
            euro(cutoff),
            f"{multiplier:.1f} × CV MAE"
        )

    with b:
        kpi(
            "PRIORITY REVIEW",
            count(selected),
            "Keluarga produk"
        )

    with c:
        kpi(
            "AVAILABLE SLOTS",
            count(capacity - selected),
            "Sisa kapasitas"
        )

    with d:
        kpi(
            "REVIEW SHARE",
            f"{100 * selected / available:.2f}%",
            "Dari seluruh katalog"
        )

    utilization = 100 * selected / capacity

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=utilization,
            number={
                "suffix": "%",
                "font": {"color": GREEN}
            },
            title={
                "text": "Review Capacity Utilization"
            },
            gauge={
                "axis": {
                    "range": [0, 100]
                },
                "bar": {
                    "color": GREEN
                },
                "bgcolor": DARK,
                "steps": [
                    {
                        "range": [0, 50],
                        "color": "#15485A"
                    },
                    {
                        "range": [50, 80],
                        "color": "#196976"
                    },
                    {
                        "range": [80, 100],
                        "color": "#23888B"
                    }
                ]
            }
        )
    )

    chart(fig, 340)

    section("03 / Sensitivity Analysis")

    simulation_rows = []

    for mult in np.arange(0, 3.01, 0.1):

        mult = round(float(mult), 1)

        results = select_candidates(
            mult,
            capacity
        )

        simulation_rows.append(
            {
                "Multiplier": mult,
                "Threshold EUR": threshold * mult,
                "Priority products": len(results)
            }
        )

    sensitivity = pd.DataFrame(
        simulation_rows
    )

    fig = px.line(
        sensitivity,
        x="Multiplier",
        y="Priority products",
        markers=True,
        title="Dampak Threshold terhadap Jumlah Prioritas",
        hover_data=["Threshold EUR"],
        color_discrete_sequence=[GREEN]
    )

    fig.add_vline(
        x=multiplier,
        line_color=ORANGE,
        line_dash="dash"
    )

    fig.update_yaxes(
        rangemode="tozero"
    )

    chart(fig)

    if winner == "Median baseline":

        st.warning(
            "Model terpilih adalah Median Baseline. "
            "Sesuai aturan notebook, sistem tidak "
            "menghasilkan prioritas otomatis."
        )

    elif simulation.empty:

        st.info(
            "Tidak ada produk yang memenuhi "
            "ambang simulasi saat ini."
        )

    else:

        insight(
            "Business Impact",
            f"Dengan kapasitas {capacity} dan "
            f"threshold {euro(cutoff)}, terdapat "
            f"{selected} produk yang masuk "
            "antrean verifikasi awal. "
            f"{available - selected} listing lainnya "
            "berada di luar antrean awal. "
            "Hal ini bukan penghematan finansial aktual."
        )

        section("04 / Simulated Product Queue")

        simulation_export = simulation.copy()

        simulation_export = simulation_export.rename(
            columns={
                "shortlisted": "original_shortlisted"
            }
        )

        simulation_export["simulated_priority"] = True
        simulation_export["multiplier"] = multiplier
        simulation_export["capacity"] = capacity
        simulation_export["threshold_eur"] = cutoff

        st.dataframe(
            simulation_export.round(2),
            width="stretch",
            hide_index=True
        )

        download(
            simulation_export,
            "decision_simulation.csv",
            "simulation_download"
        )

    if not scenarios.empty:

        with st.expander(
            "Lihat skenario asli dari Google Colab"
        ):
            st.dataframe(
                scenarios.round(2),
                width="stretch",
                hide_index=True
            )

    st.caption(
        "Simulasi memakai benchmark yang sudah dihitung "
        "oleh notebook. Model tidak dilatih ulang dan "
        "file shortlist asli tidak diubah."
    )


# ============================================================
# 14. BUSINESS INSIGHTS
# ============================================================

elif menu == "💡 Business Insights":

    hero(
        "BUSINESS INSIGHTS",
        "From Data to Business Decisions"
    )

    section("01 / Temuan Analisis")

    expected = {
        "Question",
        "Finding",
        "Business implication"
    }

    if expected.issubset(insights.columns):

        for i, (_, row) in enumerate(
            insights.iterrows(),
            start=1
        ):

            with st.expander(
                f"{i}. {row['Question']}",
                expanded=True
            ):

                st.write("**Finding**")
                st.write(row["Finding"])

                st.write("**Business Implication**")
                st.write(
                    row["Business implication"]
                )

    else:

        st.info(
            "business_insights.csv belum tersedia "
            "atau kolomnya belum lengkap."
        )

    section("02 / Business Recommendations")

    insight(
        "01 — Prioritize",
        "Gunakan shortlist untuk menentukan urutan "
        "pemeriksaan produk apabila aturan model "
        "mengizinkan prioritas otomatis."
    )

    insight(
        "02 — Verify",
        "Konfirmasi harga, kondisi raket, stok, "
        "biaya aktual dan syarat pemasok."
    )

    insight(
        "03 — Monitor",
        "Pantau perubahan katalog serta performa "
        "model setelah data diperbarui."
    )

    insight(
        "04 — Improve",
        "Tambahkan data biaya pengadaan dan penjualan "
        "sebelum mengembangkan estimasi profitabilitas."
    )

    section("03 / Business Limitations")

    st.warning(
        "Dataset merupakan snapshot harga katalog. "
        "Tidak tersedia informasi lengkap mengenai "
        "transaksi, permintaan, persediaan, biaya "
        "pengadaan dan keuntungan aktual."
    )


# ============================================================
# 15. DOWNLOAD CENTER
# ============================================================

elif menu == "📥 Download Center":

    hero(
        "DOWNLOAD CENTER",
        "Export Data • Analytics • Business Evidence"
    )

    file_list = {
        "Clean Rackets": "clean_rackets.csv",
        "Price Benchmarks": "benchmarks.csv",
        "Model Metrics": "model_metrics.csv",
        "Product Shortlist": "shortlist.csv",
        "Feature Importance": "forest_drivers.csv",
        "Sensitivity Analysis": "rule_sensitivity.csv",
        "Shape Prices": "shape_prices.csv",
        "Brand Prices": "brand_prices.csv",
        "Business Insights": "business_insights.csv",
        "Raw Profile": "raw_profile.csv",
        "Before and After": "before_after.csv"
    }

    available = sum(
        (DATA / file).is_file()
        for file in file_list.values()
    )

    a, b = st.columns(2)

    with a:
        kpi(
            "AVAILABLE FILES",
            f"{available} / {len(file_list)}"
        )

    with b:
        kpi(
            "MISSING FILES",
            count(len(file_list) - available)
        )

    section("Dataset Library")

    for i, (label, filename) in enumerate(
        file_list.items()
    ):

        path = DATA / filename

        with st.expander(
            f"{label} — {filename}"
        ):

            if not path.is_file():

                st.warning(
                    "File belum ditemukan."
                )

                continue

            try:

                data = pd.read_csv(path)

                st.caption(
                    f"{len(data):,} baris • "
                    f"{len(data.columns)} kolom"
                )

                st.dataframe(
                    data.head(10),
                    width="stretch",
                    hide_index=True
                )

                download(
                    data,
                    filename,
                    f"file_download_{i}"
                )

            except Exception as error:

                st.error(
                    f"Tidak dapat membaca file: {error}"
                )


# ============================================================
# 16. ABOUT PROJECT
# ============================================================

elif menu == "👤 About Project":

    hero(
        "ABOUT PROJECT",
        "Enterprise Analytics Final Project"
    )

    left, right = st.columns(2)

    with left:

        section("Student Information")

        st.write("**Nama:** Eduardo")
        st.write("**NIM:** 2602092125")
        st.write("**Mata Kuliah:** Enterprise Analytics")
        st.write("**Kode:** ISYS6933003")

        section("Technology Stack")

        st.markdown(
            """
            - Python
            - Google Colab
            - Pandas
            - NumPy
            - Scikit-learn
            - Streamlit
            - Plotly
            - GitHub
            """
        )

    with right:

        section("Business Case")

        st.write(
            "Proyek ini membantu buyer pada bisnis "
            "retail padel membandingkan harga katalog "
            "raket berdasarkan spesifikasi dan "
            "menentukan prioritas pemeriksaan pemasok."
        )

        section("Analytics Framework")

        st.markdown(
            """
            - Descriptive Analytics
            - Predictive Analytics
            - Prescriptive Analytics
            - Decision Support System
            """
        )

    section("Data Pipeline")

    st.code(
        "PadelTrue Catalogue\\n"
        "        ↓\\n"
        "Data Ingestion\\n"
        "        ↓\\n"
        "Data Cleaning & Feature Engineering\\n"
        "        ↓\\n"
        "Exploratory Data Analysis\\n"
        "        ↓\\n"
        "Machine Learning & Group Validation\\n"
        "        ↓\\n"
        "Product Benchmark & Shortlist\\n"
        "        ↓\\n"
        "Interactive Streamlit Dashboard"
        .replace("\\n", "\n")
    )

    section("Data Attribution")

    st.markdown(
        """
        Dataset: [PadelTrue — Padel Racket Data]
        (https://github.com/odedkovach/padel-racket-data)

        License: [CC BY 4.0]
        (https://creativecommons.org/licenses/by/4.0/)
        """.replace("]\n        (", "](")
    )

    st.caption(
        "Perubahan data meliputi filter EUR, normalisasi "
        "kategori, parsing berat, pemodelan harga, "
        "dan penyusunan prioritas pemeriksaan."
    )

    st.link_button(
        "Buka Repository Project",
        GITHUB
    )


# ============================================================
# 17. FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        <b>🎾 PADEL INTELLIGENCE 2.0</b>
        <br><br>
        EDUARDO • 2602092125
        <br>
        ENTERPRISE ANALYTICS • ISYS6933003
        <br><br>
        Data Source: PadelTrue — CC BY 4.0
        <br>
        Catalogue Benchmarking • Human Verification Required
    </div>
    """,
    unsafe_allow_html=True
)
