import pandas as pd
import streamlit as st
import plotly.express as px
from analysis import analyze

st.set_page_config(page_title="SaaS License & Cost Intelligence", layout="wide")
st.title("SaaS License & Cost Intelligence")
st.caption("Synthetic-data decision support · recommendations require human review")
st.warning("Potential savings are estimates, not realized savings. No access changes are performed.")
uploaded = st.sidebar.file_uploader("Upload license inventory CSV", type="csv")
source = pd.read_csv(uploaded) if uploaded else pd.read_csv("data/demo_inventory.csv")
with st.sidebar:
    st.header("Analysis assumptions")
    as_of = st.date_input("Analysis as-of date", value=pd.Timestamp.today().date())
    days = st.number_input("Renewal window (days)", min_value=1, max_value=365, value=90)
    threshold = st.slider("Low utilization threshold", min_value=0.0, max_value=1.0, value=0.5, step=0.05)
try:
    result = analyze(source, as_of=as_of, window_days=int(days), active_threshold=threshold)
except Exception as exc:
    st.error(f"Could not analyze input: {exc}")
    st.stop()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Applications", result.application.nunique())
c2.metric("Assigned seats", int(result.assigned_seats.sum()))
c3.metric("Review candidates", int(result.review_recommended.sum()))
c4.metric("Potential annual savings", f"${result.potential_annual_savings.sum():,.0f}")
st.caption("Estimate formula: max(assigned seats − active users in prior 30 days, 0) × annual cost per seat. Not adjusted for contract minimums, taxes, service criticality, or license reassignment restrictions.")
left, right = st.columns(2)
with left:
    st.subheader("Utilization by application")
    st.plotly_chart(px.bar(result, x="application", y="utilization", color="department", range_y=[0,1], labels={"utilization":"30-day utilization"}), use_container_width=True)
with right:
    st.subheader("Potential savings by application")
    st.plotly_chart(px.bar(result, x="application", y="potential_annual_savings", color="department", labels={"potential_annual_savings":"Potential annual savings (USD)"}), use_container_width=True)
st.subheader("Human review queue")
queue = result[result.review_recommended][["application", "department", "assigned_seats", "active_users_30d", "renewal_date", "potential_reclaim_seats", "potential_annual_savings", "recommendation_reason"]]
st.dataframe(queue, use_container_width=True, hide_index=True)
st.download_button("Download review queue CSV", queue.to_csv(index=False).encode(), "review_queue.csv", "text/csv")
st.info("Approval and audit trail are represented as a review queue in this MVP; there is no identity integration, workflow engine, or automated deprovisioning.")
