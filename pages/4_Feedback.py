import streamlit as st
import pandas as pd
import datetime

st.title("💬 Customer Feedback")

# Initialize feedback storage in session state
if "feedback_data" not in st.session_state:
    st.session_state["feedback_data"] = pd.DataFrame(columns=["Name", "Feedback", "Rating", "Category", "Timestamp"])

# Input Form
with st.form("feedback_form", clear_on_submit=True):
    name = st.text_input("Your Name")
    category = st.selectbox("Feedback Category", ["Overall", "Dashboard UI", "AI Insights", "Reports", "Performance", "Other"])
    feedback = st.text_area("Share your feedback")
    rating = st.slider("Rate our dashboard", 1, 5, 3, help="1 = Poor 😞, 5 = Excellent 🌟")
    submitted = st.form_submit_button("Submit")

    if submitted:
        new_feedback = {
            "Name": name if name else "Anonymous",
            "Feedback": feedback,
            "Rating": rating,
            "Category": category,
            "Timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        st.session_state["feedback_data"] = pd.concat(
            [st.session_state["feedback_data"], pd.DataFrame([new_feedback])],
            ignore_index=True
        )
        st.success("✅ Thank you for your feedback!")

# Show Recent Feedback
if not st.session_state["feedback_data"].empty:
    st.subheader("📝 Recent Feedback")
    st.dataframe(st.session_state["feedback_data"].tail(5))

    # Feedback Insights
    st.subheader("📊 Feedback Insights")
    avg_rating = st.session_state["feedback_data"]["Rating"].mean()
    st.metric("Average Rating", f"{avg_rating:.2f} ⭐")

    # Category counts
    category_counts = st.session_state["feedback_data"]["Category"].value_counts()
    st.bar_chart(category_counts)

    # Optional: Sentiment Analysis placeholder
    st.info("✨ Connect to an AI model (e.g., GPT) to auto-analyze sentiment and summarize key themes in feedback.")
