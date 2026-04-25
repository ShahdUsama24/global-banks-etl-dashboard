"""
app.py — Streamlit UI for the Banks Market Cap ETL project.

Run with:
    streamlit run app.py
"""

import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from etl import (
    DB_PATH,
    OUTPUT_CSV,
    TABLE_NAME,
    load_to_csv,
    load_to_db,
    run_pipeline,
    extract,
    transform,
    CSV_PATH,
)

# ─────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="Global Banks Dashboard",
    page_icon="🏦",
    layout="wide",
)

# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────

@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame | None:
    """Load data from DB or CSV if available."""
    if DB_PATH.exists():
        with sqlite3.connect(DB_PATH) as conn:
            return pd.read_sql_query(f"SELECT * FROM {TABLE_NAME}", conn)
    if OUTPUT_CSV.exists():
        return pd.read_csv(OUTPUT_CSV)
    return None


def kpi_card(col, label: str, value: str, delta: str = "") -> None:
    col.metric(label=label, value=value, delta=delta or None)


# ─────────────────────────────────────────────
# Sidebar – ETL controls
# ─────────────────────────────────────────────

with st.sidebar:
    st.title("⚙️ ETL Controls")
    st.markdown("---")

    st.subheader("Run Pipeline")
    run_full = st.button("▶ Run Full ETL", use_container_width=True, type="primary")

    st.markdown("---")
    st.subheader("Step-by-step")
    run_extract = st.button("1. Extract", use_container_width=True)
    run_transform = st.button("2. Transform", use_container_width=True)
    run_load = st.button("3. Load to DB", use_container_width=True)

    st.markdown("---")
    st.caption("Exchange rate file: `exchange_rate.csv`")
    st.caption("Output DB: `Banks.db`")

# ─────────────────────────────────────────────
# Pipeline execution
# ─────────────────────────────────────────────

if run_full:
    with st.spinner("Running full ETL pipeline…"):
        try:
            df_result = run_pipeline()
            st.cache_data.clear()
            st.success(f"✅ Pipeline complete — {len(df_result)} banks loaded.")
        except Exception as exc:
            st.error(f"Pipeline failed: {exc}")

if run_extract:
    with st.spinner("Extracting…"):
        try:
            st.session_state["extracted"] = extract()
            st.success("✅ Extraction complete.")
        except Exception as exc:
            st.error(f"Extraction failed: {exc}")

if run_transform:
    if "extracted" not in st.session_state:
        st.warning("Run Extract first.")
    else:
        with st.spinner("Transforming…"):
            try:
                st.session_state["transformed"] = transform(
                    st.session_state["extracted"]
                )
                st.success("✅ Transformation complete.")
            except Exception as exc:
                st.error(f"Transform failed: {exc}")

if run_load:
    if "transformed" not in st.session_state:
        st.warning("Run Extract → Transform first.")
    else:
        with st.spinner("Loading…"):
            try:
                df_t = st.session_state["transformed"]
                load_to_csv(df_t, OUTPUT_CSV)
                load_to_db(df_t, DB_PATH)
                st.cache_data.clear()
                st.success("✅ Data loaded to CSV and DB.")
            except Exception as exc:
                st.error(f"Load failed: {exc}")

# ─────────────────────────────────────────────
# Main content
# ─────────────────────────────────────────────

st.title("🏦 Global Banks Market Cap Dashboard")
st.markdown("Data sourced from Wikipedia via the Wayback Machine (2023-09-08).")

df = load_data()

if df is None:
    st.info(
        "No data found. Click **▶ Run Full ETL** in the sidebar to fetch and load data."
    )
    st.stop()

# ── KPI row ──────────────────────────────────
st.markdown("### Key Statistics")
c1, c2, c3, c4 = st.columns(4)
kpi_card(c1, "Banks tracked", str(len(df)))
kpi_card(c2, "Largest (USD B)", f"${df['MC_USD_Billion'].max():,.2f}")
kpi_card(c3, "Average (USD B)", f"${df['MC_USD_Billion'].mean():,.2f}")
kpi_card(c4, "Total (USD B)", f"${df['MC_USD_Billion'].sum():,.2f}")

st.markdown("---")

# ── Filters ──────────────────────────────────
st.markdown("### 🔍 Filter & Explore")

col_search, col_currency, col_top = st.columns([3, 2, 2])

search = col_search.text_input("Search by bank name", placeholder="e.g. JPMorgan")

currency_options = {"USD": "MC_USD_Billion", "GBP": "MC_GBP_Billion",
                    "EUR": "MC_EUR_Billion", "INR": "MC_INR_Billion"}
currency = col_currency.selectbox("Display currency", list(currency_options.keys()))
cap_col = currency_options[currency]

top_n = col_top.slider("Show top N banks", min_value=5, max_value=len(df), value=10)

filtered = df.copy()
if search:
    filtered = filtered[filtered["Bank name"].str.contains(search, case=False, na=False)]
filtered = filtered.sort_values("MC_USD_Billion", ascending=False).head(top_n)

# ── Table ─────────────────────────────────────
display_cols = ["Rank", "Bank name", "MC_USD_Billion", cap_col] if cap_col != "MC_USD_Billion" else ["Rank", "Bank name", "MC_USD_Billion"]
st.dataframe(
    filtered[display_cols].style.format(
        {c: "{:,.2f}" for c in display_cols if "MC_" in c}
    ),
    use_container_width=True,
    hide_index=True,
)

st.markdown("---")

# ── Charts ────────────────────────────────────
st.markdown("### 📊 Visualisations")

tab1, tab2, tab3 = st.tabs(["Bar chart", "Treemap", "Currency comparison"])

with tab1:
    fig = px.bar(
        filtered.sort_values(cap_col),
        x=cap_col,
        y="Bank name",
        orientation="h",
        color=cap_col,
        color_continuous_scale="Blues",
        labels={cap_col: f"Market Cap ({currency} B)", "Bank name": ""},
        title=f"Top {len(filtered)} Banks by Market Cap ({currency})",
    )
    fig.update_layout(coloraxis_showscale=False, plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig2 = px.treemap(
        df.head(20),
        path=["Bank name"],
        values="MC_USD_Billion",
        color="MC_USD_Billion",
        color_continuous_scale="Blues",
        title="Market Cap Treemap — Top 20 Banks (USD B)",
    )
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    top5 = df.nlargest(5, "MC_USD_Billion")
    melt = top5.melt(
        id_vars="Bank name",
        value_vars=["MC_USD_Billion", "MC_GBP_Billion", "MC_EUR_Billion", "MC_INR_Billion"],
        var_name="Currency",
        value_name="Market Cap (B)",
    )
    melt["Currency"] = melt["Currency"].str.replace("MC_", "").str.replace("_Billion", "")
    fig3 = px.bar(
        melt,
        x="Bank name",
        y="Market Cap (B)",
        color="Currency",
        barmode="group",
        title="Top 5 Banks — Market Cap across Currencies",
    )
    fig3.update_layout(plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig3, use_container_width=True)

# ── SQL explorer ─────────────────────────────
st.markdown("---")
st.markdown("### 🗄️ SQL Explorer")

default_sql = f'SELECT "Bank name", MC_USD_Billion FROM {TABLE_NAME} ORDER BY MC_USD_Billion DESC LIMIT 5'
user_sql = st.text_area("Run a custom SQL query against Banks.db", value=default_sql, height=80)

if st.button("Run Query"):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            result = pd.read_sql_query(user_sql, conn)
        st.dataframe(result, use_container_width=True)
    except Exception as exc:
        st.error(f"Query error: {exc}")

# ── Download ─────────────────────────────────
st.markdown("---")
st.download_button(
    "⬇️ Download CSV",
    data=df.to_csv(index=False).encode(),
    file_name="Largest_banks_data.csv",
    mime="text/csv",
)
