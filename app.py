
import streamlit as st
import pandas as pd
import plotly.express as px

from src.database import get_anomalies, get_anomaly_count

from src.email_alert import send_critical_alerts
# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Business Anomaly Agent",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# LOAD DATA
# --------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/processed/business_data_with_anomalies.csv"
    )

    df["Date"] = pd.to_datetime(df["Date"])

    report = pd.read_csv(
        "reports/business_anomaly_explanations.csv"
    )

    report["Date"] = pd.to_datetime(report["Date"])

    return df, report


try:
    df, report = load_data()

except FileNotFoundError:
    st.error(
        "Required data files not found. "
        "Run the data processing scripts first."
    )
    st.stop()


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("📊 Business Anomaly Agent")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Business Trends",
        "Anomaly Detection",
        "Email Alerts",
        "AI Insights",
        "Database History",
        "Reports"

    ]
)

# --------------------------------
# OVERVIEW PAGE
# --------------------------------

if page == "Overview":

    st.title("Business Performance Dashboard")

    st.write(
        "Monitor business performance and detect unusual changes."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"₹{df['Revenue'].sum():,.0f}"
    )

    col2.metric(
        "Total Orders",
        f"{df['Orders'].sum():,.0f}"
    )

    col3.metric(
        "Website Traffic",
        f"{df['Traffic'].sum():,.0f}"
    )

    col4.metric(
        "Total Refunds",
        f"{df['Refunds'].sum():,.0f}"
    )

    st.subheader("Revenue Overview")

    fig = px.line(
        df,
        x="Date",
        y="Revenue",
        title="Daily Revenue Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Anomaly Summary")

    critical = (report["Severity"] == "Critical").sum()
    high = (report["Severity"] == "High").sum()
    medium = (report["Severity"] == "Medium").sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Critical Anomalies", critical)
    c2.metric("High Anomalies", high)
    c3.metric("Medium Anomalies", medium)


# --------------------------------
# BUSINESS TRENDS PAGE
# --------------------------------

elif page == "Business Trends":

    st.title("Business Trends Analysis")

    metric = st.selectbox(
        "Select Business Metric",
        [
            "Revenue",
            "Orders",
            "Traffic",
            "Cost",
            "Refunds",
            "Conversion_Rate"
        ]
    )

    fig = px.line(
        df,
        x="Date",
        y=metric,
        title=f"{metric} Trend"
    )

    st.plotly_chart(fig, width="stretch")


# --------------------------------
# ANOMALY DETECTION PAGE
# --------------------------------

elif page == "Anomaly Detection":

    st.title("Detected Business Anomalies")

    st.write(
        "The following table contains unusual business metric movements."
    )

    st.dataframe(
        report[
            [
                "Date",
                "Metric",
                "Actual_Value",
                "Expected_Value",
                "Percentage_Change",
                "Severity",
                "Direction"
            ]
        ],
        width="stretch"
    )


# --------------------------------
# AI INSIGHTS PAGE
# --------------------------------

elif page == "AI Insights":

    st.title("Business Intelligence Insights")

    for _, row in report.iterrows():

        with st.expander(
            f"{row['Metric']} | {row['Severity']} | "
            f"{row['Date'].date()}"
        ):

            st.write(row["AI_Summary"])

            st.write(
                f"Actual Value: {row['Actual_Value']}"
            )

            st.write(
                f"Expected Value: {row['Expected_Value']}"
            )
# --------------------------------
# Email Alerts
# --------------------------------
elif page == "Email Alerts":

    st.title("Business Email Alert System")

    st.write(
        "Send email notifications when Critical business "
        "anomalies are detected."
    )

    # Display critical anomaly count
    critical_count = (report["Severity"] == "Critical").sum()

    st.metric("Critical Anomalies", critical_count)

    st.warning(
        "Click the button below to send Critical anomaly alerts "
        "to your configured email address."
    )

    if st.button("Send Critical Email Alerts"):

        with st.spinner("Sending email alerts..."):

            success, message = send_critical_alerts()

        if success:
            st.success(message)
        else:
            st.error(message)

# --------------------------------
# Database History
# --------------------------------
elif page == "Database History":

    st.title("Anomaly Database History")

    # Retrieve records from SQLite
    history = get_anomalies()

    total_records = get_anomaly_count()

    st.metric("Total Stored Anomalies", total_records)

    if not history.empty:

        st.subheader("Historical Anomaly Records")

        st.dataframe(history, width="stretch")

        # Download database history
        csv = history.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Database History",
            data=csv,
            file_name="anomaly_database_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No anomaly records found in the database.")
# --------------------------------
# REPORTS PAGE
# --------------------------------

elif page == "Reports":

    st.title("Download Business Reports")

    csv = report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Anomaly Report",
        data=csv,
        file_name="business_anomaly_report.csv",
        mime="text/csv"
    )

    st.success("Your anomaly report is ready!")
