import pandas as pd
import streamlit as st

st.set_page_config(page_title="Job Market Intelligence", layout="wide")
st.title("Job Market Intelligence Dashboard")

kpi = pd.read_csv("data/processed/market_kpis.csv")
monthly = pd.read_csv("data/processed/monthly_trend.csv")
skills = pd.read_csv("data/processed/skills_demand.csv")
salary = pd.read_csv("data/processed/salary_benchmarks.csv")

c1, c2, c3 = st.columns(3)
c1.metric("Total Jobs", f"{int(kpi[kpi.metric=='total_jobs'].value.iloc[0]):,}")
c2.metric("Median Salary (INR)", f"{int(kpi[kpi.metric=='median_salary_inr'].value.iloc[0]):,}")
c3.metric("Remote Share", f"{kpi[kpi.metric=='remote_share'].value.iloc[0]*100:.1f}%")

st.subheader("Monthly Hiring Trend")
st.line_chart(monthly.set_index("month")["total_jobs"])

st.subheader("Top Skills by Demand")
st.dataframe(skills.head(20), use_container_width=True)

st.subheader("Salary Benchmarks")
st.dataframe(salary.sort_values("median_salary_inr", ascending=False), use_container_width=True)
