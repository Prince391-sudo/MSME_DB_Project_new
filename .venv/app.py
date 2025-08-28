import streamlit as st
import pandas as pd

st.set_page_config(page_title="MSME Analytics", layout="wide")

st.title("📊 MSME Data Analytics Platform")

st.markdown("### Upload your Excel/CSV file to begin")

uploaded_file = st.file_uploader("Upload Excel or CSV", type=["xlsx", "csv"])

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.session_state["data"] = df
    st.success("✅ File uploaded successfully! Navigate to Dashboard.")
    st.dataframe(df.head())
else:
    st.warning("⚠️ Please upload a file to continue.")

