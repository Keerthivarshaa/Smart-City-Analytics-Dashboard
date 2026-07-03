# ==========================================================
# Smart City Initiative Impact Assessment Dashboard
# app.py
# ==========================================================
# Data storytelling dashboard built strictly on top of
# smart_city_analysis_output.csv (output of analysis.py).
# No re-cleaning, no re-engineering, no new columns.
# ==========================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Smart City Analytics Dashboard",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# GLOBAL STYLE (light SaaS-style polish)
# ==========================================================

st.markdown("""
    <style>
        .block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
        div[data-testid="stMetric"] {
            background-color: #ffffff;
            border: 1px solid #e6e6e6;
            border-radius: 10px;
            padding: 14px 16px 6px 16px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        }
        div[data-testid="stMetricLabel"] {font-weight: 600; color: #555;}
        .insight-box {
            background-color: #f5f8ff;
            border-left: 4px solid #4A6CF7;
            padding: 10px 14px;
            border-radius: 6px;
            font-size: 0.92rem;
            color: #333;
            margin-top: -6px;
            margin-bottom: 18px;
        }
        h1, h2, h3 {color: #1f2937;}
    </style>
""", unsafe_allow_html=True)


def insight(text: str):
    """Render a short standardized insight callout under a chart."""
    st.markdown(f"<div class='insight-box'>💡 {text}</div>", unsafe_allow_html=True)


# ==========================================================
# DATA LOADING (cached, single source of truth)
# ==========================================================

DATA_PATH = "smart_city_analysis_output.csv"

MONTH_ORDER = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

TRAFFIC_ORDER = ["Low", "Medium", "High", "Severe"]
SEGMENT_ORDER = ["Low", "Medium", "High"]


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    if "anomaly" in df.columns:
        df["anomaly"] = df["anomaly"].astype(bool)
    df["month"] = pd.Categorical(df["month"], categories=MONTH_ORDER, ordered=True)
    if "traffic_congestion" in df.columns:
        df["traffic_congestion"] = pd.Categorical(
            df["traffic_congestion"], categories=TRAFFIC_ORDER, ordered=True
        )
    if "citizen_segment" in df.columns:
        df["citizen_segment"] = pd.Categorical(
            df["citizen_segment"], categories=SEGMENT_ORDER, ordered=True
        )
    return df


try:
    raw_df = load_data(DATA_PATH)
except FileNotFoundError:
    st.error(
        f"Could not find `{DATA_PATH}`. Place the analysis output CSV "
        "in the same folder as app.py and reload."
    )
    st.stop()

# ==========================================================
# SIDEBAR — GLOBAL FILTERS (shared across all pages)
# ==========================================================

st.sidebar.title("🏙️ Smart City Dashboard")
st.sidebar.caption("Citizen Quality of Life & Smart City Impact")

st.sidebar.markdown("### 🔍 Filters")

zone_options = sorted(raw_df["zone"].dropna().unique().tolist())
selected_zones = st.sidebar.multiselect("Zone", zone_options, default=zone_options)

segment_options = [s for s in SEGMENT_ORDER if s in raw_df["citizen_segment"].dropna().unique()]
selected_segments = st.sidebar.multiselect("Citizen Segment", segment_options, default=segment_options)

traffic_options = [t for t in TRAFFIC_ORDER if t in raw_df["traffic_congestion"].dropna().unique()]
selected_traffic = st.sidebar.multiselect("Traffic Congestion", traffic_options, default=traffic_options)

if raw_df["date"].notna().any():
    min_date = raw_df["date"].min().date()
    max_date = raw_df["date"].max().date()
    date_range = st.sidebar.date_input(
        "Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date
    )
else:
    date_range = None

st.sidebar.markdown("---")

PAGES = [
    "Overview",
    "Environment & Mobility",
    "Citizen Segmentation",
    "Zone Performance",
    "Anomaly Watch",
    "Forecast",
    "Cohorts",
]

page = st.sidebar.radio("Navigate", PAGES, index=0)

st.sidebar.markdown("---")
st.sidebar.caption("Built on `smart_city_analysis_output.csv` — read-only, no re-processing.")


# ==========================================================
# APPLY FILTERS — SINGLE SHARED DATAFRAME
# ==========================================================

def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    filtered = df.copy()

    if selected_zones:
        filtered = filtered[filtered["zone"].isin(selected_zones)]
    if selected_segments:
        filtered = filtered[filtered["citizen_segment"].isin(selected_segments)]
    if selected_traffic:
        filtered = filtered[filtered["traffic_congestion"].isin(selected_traffic)]

    if date_range and isinstance(date_range, tuple) and len(date_range) == 2:
        start, end = date_range
        filtered = filtered[
            (filtered["date"] >= pd.Timestamp(start)) &
            (filtered["date"] <= pd.Timestamp(end))
        ]

    return filtered


df = apply_filters(raw_df)

if df.empty:
    st.warning("No records match the current filter selection. Adjust filters in the sidebar.")
    st.stop()


# ==========================================================
# SHARED KPI HELPER
# ==========================================================

def render_kpis(data: pd.DataFrame):
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Avg Quality of Life", f"{data['quality_of_life_index'].mean():.1f}")
    c2.metric("Avg Health Score", f"{data['health_score'].mean():.1f}")
    c3.metric("Avg AQI", f"{data['air_quality_index'].mean():.1f}")
    c4.metric("Avg Commute Time (min)", f"{data['avg_commute_time'].mean():.1f}")
    c5.metric("Total Citizens", f"{data['citizen_id'].nunique():,}")


# ==========================================================
# PAGE 1 — OVERVIEW
# ==========================================================

def page_overview(data: pd.DataFrame):
    st.title("📊 Overview")
    st.caption("City-wide snapshot of quality of life, health, and smart city performance.")

    render_kpis(data)
    st.markdown("---")

    col1, col2 = st.columns([1.3, 1])

    with col1:
        st.subheader("Monthly Average Quality of Life")
        monthly = (
            data.groupby("month", observed=True)["quality_of_life_index"]
            .mean()
            .reindex(MONTH_ORDER)
            .dropna()
            .reset_index()
        )
        fig = px.line(
            monthly, x="month", y="quality_of_life_index",
            markers=True, template="plotly_white"
        )
        fig.update_layout(xaxis_title="Month", yaxis_title="Quality of Life Index", height=420)
        st.plotly_chart(fig, use_container_width=True)
        insight("QoL fluctuates across the year — use this trend to spot seasonal dips worth investigating.")

    with col2:
        st.subheader("Correlation Heatmap")
        numeric_cols = data.select_dtypes(include=np.number).columns
        corr = data[numeric_cols].corr()
        fig = px.imshow(
            corr, color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
            aspect="auto", template="plotly_white"
        )
        fig.update_layout(height=420, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True)
        insight("Health score, AQI, and citizen engagement show the strongest relationships with quality of life.")


# ==========================================================
# PAGE 2 — ENVIRONMENT & MOBILITY
# ==========================================================

def page_environment(data: pd.DataFrame):
    st.title("🌆 Environment & Mobility")
    st.caption("How pollution, traffic, and commuting patterns shape citizen wellbeing.")

    render_kpis(data)
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Air Quality vs Health Score")
        fig = px.scatter(
            data, x="air_quality_index", y="health_score",
            color="zone", opacity=0.6, template="plotly_white"
        )
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
        insight("Higher AQI is associated with lower health scores — pollution control directly benefits wellbeing.")

    with col2:
        st.subheader("Traffic Congestion vs Commute Time")
        fig = px.box(
            data, x="traffic_congestion", y="avg_commute_time",
            category_orders={"traffic_congestion": TRAFFIC_ORDER},
            color="traffic_congestion", template="plotly_white"
        )
        fig.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        insight("Severe congestion nearly doubles commute times compared to low-traffic conditions.")

    st.subheader("Commute Mode Distribution")
    mode_counts = data["commute_mode"].value_counts().reset_index()
    mode_counts.columns = ["commute_mode", "count"]
    fig = px.bar(
        mode_counts, x="commute_mode", y="count",
        color="commute_mode", template="plotly_white"
    )
    fig.update_layout(height=380, showlegend=False, xaxis_title="Commute Mode", yaxis_title="Citizens")
    st.plotly_chart(fig, use_container_width=True)
    insight("The dominant commute mode highlights where transport infrastructure investment matters most.")


# ==========================================================
# PAGE 3 — CITIZEN SEGMENTATION
# ==========================================================

def page_segmentation(data: pd.DataFrame):
    st.title("👥 Citizen Segmentation")
    st.caption("Citizens grouped into Low / Medium / High quality-of-life tiers.")

    render_kpis(data)
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Segment Distribution")
        seg_counts = (
            data["citizen_segment"].value_counts()
            .reindex(SEGMENT_ORDER)
            .dropna()
            .reset_index()
        )
        seg_counts.columns = ["citizen_segment", "count"]
        fig = px.bar(
            seg_counts, x="citizen_segment", y="count",
            color="citizen_segment", template="plotly_white",
            category_orders={"citizen_segment": SEGMENT_ORDER}
        )
        fig.update_layout(height=400, showlegend=False, xaxis_title="Segment", yaxis_title="Citizens")
        st.plotly_chart(fig, use_container_width=True)
        insight("The segment sizes show how balanced (or skewed) the city's quality-of-life distribution is.")

    with col2:
        st.subheader("Engagement vs Smart City Effectiveness")
        fig = px.scatter(
            data, x="citizen_engagement_score", y="smart_city_effectiveness_score",
            color="citizen_segment", opacity=0.6, template="plotly_white",
            category_orders={"citizen_segment": SEGMENT_ORDER}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
        insight("More engaged citizens tend to experience higher smart city effectiveness scores.")

    st.subheader("Segment-wise Averages")
    seg_summary = (
        data.groupby("citizen_segment", observed=True)
        .agg({
            "quality_of_life_index": "mean",
            "health_score": "mean",
            "citizen_engagement_score": "mean",
            "smart_city_effectiveness_score": "mean"
        })
        .reindex(SEGMENT_ORDER)
        .dropna(how="all")
        .round(2)
    )
    fig = px.bar(
        seg_summary.reset_index().melt(id_vars="citizen_segment", var_name="metric", value_name="value"),
        x="citizen_segment", y="value", color="metric", barmode="group",
        template="plotly_white", category_orders={"citizen_segment": SEGMENT_ORDER}
    )
    fig.update_layout(height=420, xaxis_title="Segment", yaxis_title="Average Value")
    st.plotly_chart(fig, use_container_width=True)
    insight("High segment citizens consistently outperform on health, engagement, and effectiveness metrics.")

    with st.expander("View segment summary table"):
        st.dataframe(seg_summary, use_container_width=True)


# ==========================================================
# PAGE 4 — ZONE PERFORMANCE
# ==========================================================

def page_zone_performance(data: pd.DataFrame):
    st.title("🗺️ Zone Performance")
    st.caption("Comparing zones on quality of life, health, environment, and smart city effectiveness.")

    render_kpis(data)
    st.markdown("---")

    zone_summary = (
        data.groupby("zone")
        .agg({
            "quality_of_life_index": "mean",
            "health_score": "mean",
            "air_quality_index": "mean",
            "avg_commute_time": "mean",
            "smart_city_effectiveness_score": "mean"
        })
        .round(2)
        .sort_values("smart_city_effectiveness_score", ascending=False)
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Zone-wise Quality of Life")
        fig = px.box(
            data, x="zone", y="quality_of_life_index",
            color="zone", template="plotly_white"
        )
        fig.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        insight("Zones with wider QoL spread indicate more uneven citizen experience within that area.")

    with col2:
        st.subheader("Smart City Effectiveness Ranking")
        rank_df = zone_summary.reset_index().sort_values("smart_city_effectiveness_score")
        fig = px.bar(
            rank_df, x="smart_city_effectiveness_score", y="zone",
            orientation="h", color="smart_city_effectiveness_score",
            color_continuous_scale="Blues", template="plotly_white"
        )
        fig.update_layout(height=420, xaxis_title="Effectiveness Score", yaxis_title="Zone")
        st.plotly_chart(fig, use_container_width=True)

        if not zone_summary.empty:
            best_zone = zone_summary["smart_city_effectiveness_score"].idxmax()
            worst_zone = zone_summary["smart_city_effectiveness_score"].idxmin()
            insight(f"**{best_zone}** leads in smart city effectiveness, while **{worst_zone}** trails — a target for investment.")

    st.subheader("Zone Performance Summary")
    st.dataframe(zone_summary, use_container_width=True)


# ==========================================================
# PAGE 5 — ANOMALY WATCH
# ==========================================================

def page_anomaly(data: pd.DataFrame):
    st.title("🚨 Anomaly Watch")
    st.caption("Citizens and zones flagged by rule-based anomaly detection (high AQI, low health/QoL, long commute).")

    render_kpis(data)
    st.markdown("---")

    show_anomalies_only = st.toggle("Show anomalies only", value=False)

    view_data = data[data["anomaly"]] if show_anomalies_only else data

    col1, col2 = st.columns([1.3, 1])

    with col1:
        st.subheader("Health Score vs Quality of Life")
        fig = px.scatter(
            view_data, x="health_score", y="quality_of_life_index",
            color="anomaly", opacity=0.65, template="plotly_white",
            color_discrete_map={True: "#E4572E", False: "#4A6CF7"}
        )
        fig.update_layout(height=440)
        st.plotly_chart(fig, use_container_width=True)
        insight("Anomalies cluster at low health/QoL — these citizens face compounding environmental and service risks.")

    with col2:
        total = len(data)
        anomaly_count = int(data["anomaly"].sum())
        pct = (anomaly_count / total * 100) if total else 0
        st.metric("Flagged Anomalies", f"{anomaly_count:,}", f"{pct:.1f}% of filtered citizens")

        low_qol_count = int((data["quality_of_life_index"] < 40).sum())
        st.metric("Citizens with QoL < 40", f"{low_qol_count:,}")

    st.subheader("Anomaly Records")
    anomaly_cols = [
        "citizen_id", "zone", "citizen_segment", "air_quality_index",
        "health_score", "avg_commute_time", "quality_of_life_index", "anomaly"
    ]
    st.dataframe(
        data[data["anomaly"]][anomaly_cols].sort_values("quality_of_life_index"),
        use_container_width=True, height=300
    )

    st.subheader("Low Quality of Life Citizens (< 40)")
    low_qol_cols = [
        "citizen_id", "zone", "citizen_segment", "health_score",
        "air_quality_index", "avg_commute_time", "quality_of_life_index"
    ]
    st.dataframe(
        data[data["quality_of_life_index"] < 40][low_qol_cols].sort_values("quality_of_life_index"),
        use_container_width=True, height=300
    )
    insight("These citizens represent the highest-priority group for targeted city services and intervention.")


# ==========================================================
# PAGE 6 — FORECAST  (Day 8 module — additive, no changes above)
# ==========================================================

def page_forecast(data: pd.DataFrame):
    st.title("🔮 Forecast")
    st.caption("Simple trend-based projection of Quality of Life for the upcoming quarter.")

    monthly = (
        data.groupby("month", observed=True)["quality_of_life_index"]
        .mean()
        .reindex(MONTH_ORDER)
        .dropna()
    )

    if len(monthly) < 3:
        st.warning("Not enough monthly data in the current filter selection to build a forecast.")
        return

    y = monthly.values
    x = np.arange(len(y))

    # Simple linear trend extrapolation (no external forecasting library needed)
    slope, intercept = np.polyfit(x, y, 1)

    future_steps = 3
    future_x = np.arange(len(y), len(y) + future_steps)
    future_y = slope * future_x + intercept
    future_y = np.clip(future_y, 20, 100)

    projected_next_quarter = float(np.mean(future_y))

    c1, c2, c3 = st.columns(3)
    c1.metric("Current Avg QoL", f"{y.mean():.1f}")
    c2.metric("Trend Slope (per month)", f"{slope:+.2f}")
    c3.metric("Projected QoL — Next Quarter", f"{projected_next_quarter:.1f}")

    st.markdown("---")
    st.subheader("Historical Trend + Forecast")

    hist_labels = list(monthly.index)
    future_labels = [f"Future {i+1}" for i in range(future_steps)]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=hist_labels, y=y, mode="lines+markers", name="Historical",
        line=dict(color="#4A6CF7")
    ))
    fig.add_trace(go.Scatter(
        x=future_labels, y=future_y, mode="lines+markers", name="Forecast",
        line=dict(color="#E4572E", dash="dash")
    ))
    fig.update_layout(
        template="plotly_white", height=440,
        xaxis_title="Period", yaxis_title="Quality of Life Index"
    )
    st.plotly_chart(fig, use_container_width=True)
    insight("This is a simple linear projection based on historical monthly averages — treat as directional, not exact.")


# ==========================================================
# PAGE 7 — COHORTS  (Day 9 module — additive, no changes above)
# ==========================================================

def page_cohorts(data: pd.DataFrame):
    st.title("🧬 Cohort Analysis")
    st.caption("Quality of Life and engagement trends across Zone + Segment cohorts over time.")

    if data["date"].isna().all():
        st.warning("No valid date information available to build cohorts.")
        return

    cohort_df = data.copy()
    cohort_df["cohort"] = cohort_df["zone"].astype(str) + " • " + cohort_df["citizen_segment"].astype(str)

    grouped = (
        cohort_df.groupby(["cohort", "month"], observed=True)
        .agg({
            "quality_of_life_index": "mean",
            "citizen_engagement_score": "mean"
        })
        .reset_index()
    )
    grouped["month"] = pd.Categorical(grouped["month"], categories=MONTH_ORDER, ordered=True)
    grouped = grouped.sort_values("month")

    top_cohorts = cohort_df["cohort"].value_counts().head(8).index.tolist()
    selected_cohorts = st.multiselect(
        "Cohorts to display (Zone • Segment)", sorted(cohort_df["cohort"].unique()),
        default=top_cohorts
    )

    plot_df = grouped[grouped["cohort"].isin(selected_cohorts)]

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("QoL Trend by Cohort")
        fig = px.line(
            plot_df, x="month", y="quality_of_life_index", color="cohort",
            markers=True, template="plotly_white"
        )
        fig.update_layout(height=440, xaxis_title="Month", yaxis_title="Avg Quality of Life")
        st.plotly_chart(fig, use_container_width=True)
        insight("Diverging lines highlight cohorts whose quality of life is improving or declining relative to peers.")

    with col2:
        st.subheader("Engagement Heatmap by Cohort")
        heat_pivot = plot_df.pivot_table(
            index="cohort", columns="month", values="citizen_engagement_score", observed=True
        ).reindex(columns=MONTH_ORDER)
        fig = px.imshow(
            heat_pivot, color_continuous_scale="Blues", aspect="auto", template="plotly_white"
        )
        fig.update_layout(height=440, xaxis_title="Month", yaxis_title="Cohort")
        st.plotly_chart(fig, use_container_width=True)
        insight("Darker cells mark months where a cohort's citizen engagement peaked — useful for timing outreach.")


# ==========================================================
# PAGE ROUTER
# ==========================================================

PAGE_ROUTER = {
    "Overview": page_overview,
    "Environment & Mobility": page_environment,
    "Citizen Segmentation": page_segmentation,
    "Zone Performance": page_zone_performance,
    "Anomaly Watch": page_anomaly,
    "Forecast": page_forecast,
    "Cohorts": page_cohorts,
}

PAGE_ROUTER[page](df)