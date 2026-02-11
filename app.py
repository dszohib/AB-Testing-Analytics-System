import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="A/B Testing Dashboard", layout="wide")

st.title("📊 A/B Testing Analytics Dashboard (Google Style)")
st.write("Analyze A/B test experiment results with statistical significance testing.")

DATA_PATH = "data/ab_data.csv"
REPORT_PATH = "outputs/ab_test_report.csv"

if not os.path.exists(DATA_PATH):
    st.error("❌ Dataset not found. Run: python src/generate_data.py")
    st.stop()

df = pd.read_csv(DATA_PATH)

st.subheader("📌 Experiment Dataset Preview")
st.dataframe(df.head(30), use_container_width=True)

st.subheader("📌 Group Summary")
summary = df.groupby("group").agg(
    users=("user_id", "count"),
    conversions=("converted", "sum"),
    conversion_rate=("converted", "mean"),
    avg_revenue=("revenue", "mean")
).reset_index()

summary["conversion_rate"] = (summary["conversion_rate"] * 100).round(3)
summary["avg_revenue"] = summary["avg_revenue"].round(2)

st.table(summary)

if os.path.exists(REPORT_PATH):
    report = pd.read_csv(REPORT_PATH)
    st.subheader("🏆 Final A/B Test Results Report")
    st.table(report)

else:
    st.warning("⚠️ Report not found. Run pipeline: python src/run_pipeline.py")

st.subheader("📊 Conversion Rate Chart")
chart_data = summary.set_index("group")["conversion_rate"]
st.bar_chart(chart_data)

st.subheader("📊 Average Revenue Chart")
rev_data = summary.set_index("group")["avg_revenue"]
st.bar_chart(rev_data)
