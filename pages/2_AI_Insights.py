import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🤖 AI Insights")

if "data" in st.session_state:
    df = st.session_state["data"]

    st.subheader("📌 Dataset Overview")
    st.write(f"✅ Your dataset has **{df.shape[0]} rows** and **{df.shape[1]} columns**.")
    st.write("🔎 Quick peek at the first rows:")
    st.dataframe(df.head())

    # Missing values
    missing_info = df.isnull().sum()
    if missing_info.sum() > 0:
        st.warning("⚠️ Missing values detected in some columns.")
        st.dataframe(missing_info[missing_info > 0])
    else:
        st.success("✅ No missing values detected.")

    # --- Categorical Insights ---
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    if categorical_cols:
        st.subheader("📊 Categorical Insights")
        for col in categorical_cols[:2]:  # show top 2 categorical columns
            top_values = df[col].value_counts().head(5)
            st.write(f"**Top categories in {col}:**")
            st.bar_chart(top_values)

    # --- Numeric Insights ---
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    if numeric_cols:
        st.subheader("📈 Numeric Insights")
        desc = df[numeric_cols].describe().T[["min", "mean", "max"]]
        st.dataframe(desc)

        # Alerts for skewed columns
        for col in numeric_cols:
            if df[col].nunique() == 1:
                st.info(f"ℹ Column **{col}** has the same value for all rows.")
            elif df[col].skew() > 2:
                st.warning(f"⚠ Column **{col}** is highly skewed (skewness={df[col].skew():.2f}).")

    # --- Correlation Analysis ---
    if len(numeric_cols) >= 2:
        st.subheader("🔗 Correlation Analysis")
        corr = df[numeric_cols].corr()
        fig = px.imshow(corr, text_auto=True, aspect="auto", title="Correlation Heatmap")
        st.plotly_chart(fig, use_container_width=True)

        # Alert if strong correlations
        strong_corr = corr[(corr > 0.8) & (corr < 1.0)]
        if not strong_corr.isnull().all().all():
            st.success("📈 Strong correlations found! These variables move together.")
    
    # --- AI/GPT Placeholder ---
    st.subheader("✨ AI-Powered Summaries (Optional)")
    st.info("⚡ Connect this app to OpenAI API to generate natural language insights from your dataset.")
    st.code(
        """ 
        import openai
        insights = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role":"system","content":"Analyze this dataset"},
                      {"role":"user","content": df.head().to_string()}]
        )
        st.write(insights['choices'][0]['message']['content'])
        """, language="python"
    )

else:
    st.warning("⚠️ No data uploaded. Please upload a file first.")
