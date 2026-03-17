import streamlit as st
import pandas as pd
import os

# Set page config for a professional Look
st.set_page_config(page_title="DocFusion AI Auditor", layout="wide", page_icon="🛡️")

st.title("DocFusion: Smart Document Intelligence")
st.markdown("---")

# 1. Path to our processed data
REPORT_PATH = '../data/processed/final_audit_report.csv'

# Check if the report exists
if not os.path.exists(REPORT_PATH):
    st.error(f"⚠️ Audit report not found at {REPORT_PATH}. Please run the Batch Processor first!")
else:
    # 2. Load Data
    df = pd.read_csv(REPORT_PATH)

    # 3. KPI Metrics (Executive Dashboard)
    col1, col2, col3, col4 = st.columns(4)
    
    total = len(df)
    verified = len(df[df['Final Verdict'].str.contains('🟢')])
    review = len(df[df['Final Verdict'].str.contains('🟡')])
    suspicious = len(df[df['Final Verdict'].str.contains('🔴')])

    col1.metric("Total Audited", total)
    col1.progress(1.0)
    
    col2.metric("Verified ✅", verified)
    col2.progress(verified/total if total > 0 else 0)
    
    col3.metric("Review Needed ⚠️", review)
    col3.progress(review/total if total > 0 else 0)
    
    col4.metric("Suspicious 🚩", suspicious)
    col4.progress(suspicious/total if total > 0 else 0)

    st.markdown("---")

    # 4. Smart Data Filter
    st.subheader("🔍 Detailed Audit Logs")
    status_filter = st.multiselect("Filter by Status:", 
                                   options=df['Final Verdict'].unique(), 
                                   default=df['Final Verdict'].unique())
    
    filtered_df = df[df['Final Verdict'].isin(status_filter)]

    # 5. Professional Table Display
    st.dataframe(filtered_df, use_container_width=True)

    # 6. Export for Business Use
    st.download_button(
        label="📥 Download Official Audit Report (CSV)",
        data=df.to_csv(index=False),
        file_name="DocFusion_Final_Report.csv",
        mime="text/csv"
    )

st.sidebar.info("DocFusion AI v1.0 - Professional Audit Solution")