import streamlit as st
import plotly.express as px
import pandas as pd

st.title("📈 Interactive Dashboard")

if "data" in st.session_state:
    df = st.session_state["data"]

    st.sidebar.header("🔍 Filters")

    # Detect column types
    all_cols = df.columns.tolist()
    numeric_cols = df.select_dtypes(include=['float64','int64']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    date_cols = df.select_dtypes(include=['datetime']).columns.tolist()

    # Category filter
    if categorical_cols:
        cat_col = st.sidebar.selectbox("Filter by Category Column", categorical_cols)
        selected_values = st.sidebar.multiselect(f"Select {cat_col} values", df[cat_col].unique())
        if selected_values:
            df = df[df[cat_col].isin(selected_values)]

    # Numeric filter (FIXED)
    if numeric_cols:
        num_col = st.sidebar.selectbox("Filter by Numeric Column", numeric_cols)
        min_val, max_val = float(df[num_col].min()), float(df[num_col].max())

        if min_val == max_val:
            st.sidebar.info(f"All values in **{num_col}** are the same: {min_val}")
        else:
            range_val = st.sidebar.slider(
                f"Select range for {num_col}",
                min_value=min_val,
                max_value=max_val,
                value=(min_val, max_val)
            )
            df = df[(df[num_col] >= range_val[0]) & (df[num_col] <= range_val[1])]

    # Date filter
    if date_cols:
        date_col = st.sidebar.selectbox("Filter by Date Column", date_cols)
        min_date, max_date = df[date_col].min(), df[date_col].max()
        if min_date == max_date:
            st.sidebar.info(f"All values in **{date_col}** are the same: {min_date.date()}")
        else:
            date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date])
            if len(date_range) == 2:
                df = df[(df[date_col] >= pd.to_datetime(date_range[0])) & (df[date_col] <= pd.to_datetime(date_range[1]))]

    # Chart Options
    chart_type = st.selectbox("Choose Chart Type", ["Bar", "Line", "Scatter", "Pie", "Histogram"])
    x_axis = st.selectbox("X-Axis", options=all_cols)
    y_axis = st.selectbox("Y-Axis", options=numeric_cols)

    # Chart Rendering
    if chart_type == "Bar":
        fig = px.bar(df, x=x_axis, y=y_axis, color=x_axis)
    elif chart_type == "Line":
        fig = px.line(df, x=x_axis, y=y_axis)
    elif chart_type == "Scatter":
        fig = px.scatter(df, x=x_axis, y=y_axis, color=x_axis)
    elif chart_type == "Pie":
        fig = px.pie(df, names=x_axis, values=y_axis)
    elif chart_type == "Histogram":
        fig = px.histogram(df, x=x_axis)

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("❌ No data uploaded. Go to Home page and upload a file.")
