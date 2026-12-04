import os
import streamlit as st
import pandas as pd

from dinecare_workflow import (
    DineCareEngine,
    save_feedback_history,
    load_feedback_history,
)

st.set_page_config(
    page_title="DineCare AI",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp { background-color: #f5f7fb; }
[data-testid="stSidebar"] { background-color: #172554; }
[data-testid="stSidebar"] * { color: white; }
.main-title { font-size: 32px; font-weight: 700; color: #172554; }
.subtitle { color: #64748b; font-size: 15px; }
div[data-testid="stMetric"] {
    background-color: white; padding: 18px; border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🍽️ DineCare AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Restaurant Customer Support & Feedback Intelligence System</div>',
    unsafe_allow_html=True,
)
st.divider()

st.sidebar.title("DineCare AI")
st.sidebar.caption("Customer Intelligence Platform")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Analyze Feedback", "Feedback History", "Analytics"],
)
st.sidebar.divider()
st.sidebar.caption("Powered by LangChain and Groq")


def get_api_key():
    # Streamlit Cloud Secrets first, then environment variable.
    try:
        key = st.secrets.get("GROQ_API_KEY")
        if key:
            return key
    except Exception:
        pass
    return os.getenv("GROQ_API_KEY")


@st.cache_resource
def get_engine(api_key):
    return DineCareEngine(api_key)


if page == "Dashboard":
    st.subheader("Dashboard Overview")
    history = load_feedback_history()

    if history.empty:
        total = positive = negative = high_priority = 0
    else:
        total = len(history)
        positive = (history["sentiment"].astype(str).str.lower() == "positive").sum()
        negative = (history["sentiment"].astype(str).str.lower() == "negative").sum()
        high_priority = (
            pd.to_numeric(history["urgency_score"], errors="coerce").fillna(0) >= 4
        ).sum()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Feedback", total)
    c2.metric("Positive Feedback", int(positive))
    c3.metric("Negative Feedback", int(negative))
    c4.metric("High Priority", int(high_priority))

    st.divider()
    st.subheader("Recent Customer Feedback")
    if history.empty:
        st.info("No customer feedback records available yet.")
    else:
        columns = [
            col for col in
            ["customer_id", "category", "sentiment", "urgency_score", "priority"]
            if col in history.columns
        ]
        st.dataframe(history.tail(5)[columns], use_container_width=True, hide_index=True)

    st.caption(
        "DineCare AI helps restaurant teams understand customer sentiment "
        "and prioritize complaints."
    )


elif page == "Analyze Feedback":
    st.subheader("Analyze Customer Feedback")
    st.write("Enter customer information to analyze a restaurant complaint.")

    with st.form("feedback_form"):
        customer_id = st.text_input("Customer ID", placeholder="Example: C007")
        customer_feedback = st.text_area(
            "Customer Feedback",
            placeholder="Describe the customer's complaint...",
            height=150,
        )
        submitted = st.form_submit_button("Analyze Feedback", use_container_width=True)

    if submitted:
        if not customer_id.strip() or not customer_feedback.strip():
            st.warning("Please enter both Customer ID and feedback.")
        else:
            api_key = get_api_key()
            if not api_key:
                st.error(
                    "Groq API key is not configured. Add GROQ_API_KEY "
                    "in Streamlit Cloud Settings → Secrets."
                )
            else:
                try:
                    with st.spinner("DineCare AI is analyzing customer feedback..."):
                        engine = get_engine(api_key)
                        result = engine.process_customer_feedback(
                            customer_id.strip(),
                            customer_feedback.strip(),
                        )
                        save_feedback_history([result])
                        st.session_state["analysis_result"] = result
                    st.success("Feedback analyzed and saved successfully!")
                except Exception as error:
                    st.error(f"Unable to process feedback: {error}")

    if "analysis_result" in st.session_state:
        result = st.session_state["analysis_result"]
        st.divider()
        st.subheader("AI Analysis Results")
        c1, c2, c3 = st.columns(3)
        c1.metric("Category", result["category"])
        c2.metric("Sentiment", result["sentiment"])
        c3.metric("Urgency Score", f'{result["urgency_score"]}/5')
        st.write("**Priority:**", result["priority"])
        st.write("**Customer Intent:**", result["customer_intent"])
        st.write("**Summary:**", result["summary"])
        st.divider()
        st.subheader("Recommended Action")
        st.info(result["recommended_action"])
        st.subheader("Restaurant Policy")
        st.write(result["restaurant_policy"])
        st.subheader("Management Review")
        st.write(result["management_review"])
        st.divider()
        st.subheader("Generated Customer Response")
        st.success(result["customer_response"])


elif page == "Feedback History":
    st.subheader("Customer Feedback History")
    history = load_feedback_history()

    if history.empty:
        st.info("No feedback records available.")
    else:
        search_id = st.text_input("Search by Customer ID", placeholder="Example: C001")
        filtered = history.copy()

        if search_id.strip():
            filtered = filtered[
                filtered["customer_id"].astype(str).str.contains(
                    search_id.strip(), case=False, na=False
                )
            ]

        st.write(f"Total matching records: {len(filtered)}")
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        csv_data = filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Feedback History CSV",
            data=csv_data,
            file_name="dinecare_feedback_history.csv",
            mime="text/csv",
            use_container_width=True,
        )


elif page == "Analytics":
    st.subheader("Customer Feedback Analytics")
    history = load_feedback_history()

    if history.empty:
        st.info("Analytics will appear after feedback is recorded.")
    else:
        st.write("### Sentiment Distribution")
        sentiment_counts = (
            history["sentiment"].value_counts()
            .rename_axis("Sentiment").reset_index(name="Total")
        )
        st.bar_chart(sentiment_counts, x="Sentiment", y="Total")

        st.divider()
        st.write("### Complaint Categories")
        category_counts = (
            history["category"].value_counts()
            .rename_axis("Category").reset_index(name="Total")
        )
        st.bar_chart(category_counts, x="Category", y="Total")

        st.divider()
        st.write("### Urgency Score Distribution")
        urgency_values = __import__("pandas").to_numeric(
            history["urgency_score"], errors="coerce"
        ).dropna()
        urgency_counts = (
            urgency_values.value_counts().sort_index()
            .rename_axis("Urgency Score").reset_index(name="Total")
        )
        st.bar_chart(urgency_counts, x="Urgency Score", y="Total")

        st.divider()
        st.write("### Overall Statistics")
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Records", len(history))
        c2.metric("Average Urgency", f"{urgency_values.mean():.2f}" if len(urgency_values) else "N/A")
        c3.metric("Unique Categories", history["category"].nunique())
