
import streamlit as st
from modules.categorize_transactions import categorize
from modules.analysis_engine import compute_kpis, top_merchants, monthly_summary
from modules.visualizer import category_pie, spending_timeline, monthly_bar

st.title("📊 Financial Dashboard")

if "data" not in st.session_state or st.session_state["data"] is None or st.session_state["data"].empty:
    st.warning("Please upload a bank statement on the Home page.")
    st.stop()

df = st.session_state["data"].copy()
df = categorize(df)

kpis = compute_kpis(df)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Spend", f"₹{kpis['total_spend']:,}")
c2.metric("Total Income", f"₹{kpis['total_income']:,}")
c3.metric("Net Savings", f"₹{kpis['net_savings']:,}")
c4.metric("Transactions", f"{kpis['num_txns']}")

st.markdown("### Breakdown & Trends")
colA, colB = st.columns(2)
with colA:
    st.plotly_chart(category_pie(df), use_container_width=True)
with colB:
    st.plotly_chart(spending_timeline(df), use_container_width=True)

st.markdown("### Monthly Overview")
st.plotly_chart(monthly_bar(monthly_summary(df)), use_container_width=True)

st.markdown("### Raw Transactions")
st.dataframe(df, use_container_width=True)
