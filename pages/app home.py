import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="Excel Dashboard", layout="wide")

st.title("📊 Excel Data Dashboard")
st.write("Upload your dataset and explore AI-powered insights across multiple pages.")

# Upload file
uploaded_file = st.file_uploader("📂 Upload Excel or CSV File", type=["xlsx", "xls", "csv"])

if uploaded_file:
    try:
        # Read file based on type
        if uploaded_file.name.endswith("csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # Save dataframe in session state (to use across other pages)
        st.session_state["data"] = df

        # Success message
        st.success(f"✅ File '{uploaded_file.name}' uploaded successfully!")

        # Dataset preview
        st.subheader("📑 Data Preview")
        st.dataframe(df.head(10))

        # Dataset info
        st.subheader("📌 Dataset Info")
        st.write(f"Rows: **{df.shape[0]}**, Columns: **{df.shape[1]}**")
        st.write("Columns:", ", ".join(df.columns[:10]) + ("..." if df.shape[1] > 10 else ""))

        # File format info
        st.info("💡 Navigate to the **Dashboard**, **AI Insights**, and **Reports** pages using the sidebar.")

    except Exception as e:
        st.error(f"❌ Error reading file: {e}")

else:
    st.warning("👆 Please upload a file to start.")