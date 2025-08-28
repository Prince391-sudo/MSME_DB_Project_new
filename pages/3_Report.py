import streamlit as st
from fpdf import FPDF
import tempfile
import datetime

st.title("📑 Generate Reports")

if "data" in st.session_state:
    df = st.session_state["data"]

    st.write("Preview Data:")
    st.dataframe(df.head())

    if st.button("📄 Generate PDF Report"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)

        # --- Cover Page ---
        pdf.cell(200, 10, "MSME Data Report", ln=True, align="C")
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="C")
        pdf.ln(15)

        # --- Dataset Overview ---
        pdf.set_font("Arial", "B", 14)
        pdf.cell(200, 10, "📌 Dataset Overview", ln=True)
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, f"Rows: {df.shape[0]}\nColumns: {df.shape[1]}")
        missing = df.isnull().sum().sum()
        pdf.multi_cell(0, 10, f"Missing Values: {missing}")
        pdf.ln(5)

        # --- Numeric Insights ---
        numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
        if numeric_cols:
            pdf.set_font("Arial", "B", 14)
            pdf.cell(200, 10, "📊 Numeric Column Insights", ln=True)
            pdf.set_font("Arial", size=12)
            for col in numeric_cols[:5]:  # limit first 5
                desc = df[col].describe()
                pdf.multi_cell(
                    0, 10,
                    f"{col}:\n  Min={desc['min']:.2f}, Mean={desc['mean']:.2f}, Max={desc['max']:.2f}"
                )
                pdf.ln(3)
            pdf.ln(5)

        # --- Categorical Insights ---
        categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()
        if categorical_cols:
            pdf.set_font("Arial", "B", 14)
            pdf.cell(200, 10, "📊 Categorical Column Insights", ln=True)
            pdf.set_font("Arial", size=12)
            for col in categorical_cols[:3]:  # limit first 3
                top_vals = df[col].value_counts().head(3).to_dict()
                pdf.multi_cell(0, 10, f"{col}: {top_vals}")
                pdf.ln(3)
            pdf.ln(5)

        # --- Correlation Summary ---
        if len(numeric_cols) >= 2:
            pdf.set_font("Arial", "B", 14)
            pdf.cell(200, 10, "🔗 Correlation Insights", ln=True)
            pdf.set_font("Arial", size=12)
            corr = df[numeric_cols].corr()
            strong_corr = [
                f"{col1} vs {col2}: {corr.loc[col1, col2]:.2f}"
                for col1 in numeric_cols for col2 in numeric_cols
                if col1 != col2 and abs(corr.loc[col1, col2]) > 0.7
            ]
            if strong_corr:
                for line in strong_corr[:5]:  # top 5 correlations
                    pdf.multi_cell(0, 10, line)
            else:
                pdf.multi_cell(0, 10, "No strong correlations found.")
            pdf.ln(5)

        # --- Save & Download ---
        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        pdf.output(tmp_file.name)
        with open(tmp_file.name, "rb") as f:
            st.download_button("📥 Download Report", f, file_name="report.pdf")

else:
    st.warning("⚠️ Upload a file in Home page first.")
