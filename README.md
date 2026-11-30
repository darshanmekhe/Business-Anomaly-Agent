# AI-Powered Business Anomaly Detection and Monitoring System

An intelligent business monitoring system that analyzes business performance data, detects unusual patterns using statistical methods and machine learning, explains detected anomalies, and sends email alerts for critical business issues.

## Project Overview

Businesses generate large amounts of data related to revenue, orders, website traffic, costs, refunds, and conversion rates. Unexpected changes in these metrics can indicate potential business problems.

This project helps identify such unusual patterns through automated anomaly detection and provides an interactive dashboard for monitoring business performance.

## Key Features

- **Data Processing:** Loads and cleans business performance datasets using Pandas.
- **Exploratory Data Analysis:** Analyzes business trends and generates visualizations.
- **Statistical Anomaly Detection:** Uses rolling averages and Z-scores to identify unusual changes.
- **Machine Learning Detection:** Uses the Isolation Forest algorithm to identify abnormal data patterns.
- **Anomaly Explanation:** Generates rule-based explanations and classifies anomalies by severity (Critical, High, and Medium).
- **Interactive Dashboard:** Provides business insights and visualizations through Streamlit.
- **Database Integration:** Stores detected anomalies in an SQLite database for historical analysis.
- **Email Alerts:** Sends email notifications for critical anomalies and prevents duplicate alerts.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Dashboard | Streamlit |
| Database | SQLite |
| Email Notifications | SMTP |
| Version Control | Git and GitHub |

## Business Metrics Analyzed

The project analyzes the following business metrics:

- Revenue
- Orders
- Website Traffic
- Cost
- Refunds
- Conversion Rate

The project uses a synthetic business dataset containing 180 days of daily business records.

## Anomaly Detection Methods

### 1. Statistical Anomaly Detection

Uses a rolling 14-day baseline and Z-score to identify values that differ significantly from expected business behavior.

### 2. Isolation Forest

Uses the Isolation Forest machine learning algorithm to identify unusual patterns and potential outliers in business data.

### 3. Anomaly Explanation

A rule-based explanation engine assigns severity levels and generates business-oriented explanations for detected anomalies.

## Project Structure

```text
Business_Anomaly_Agent/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── anomaly_detection.py
│   ├── ai_explanation.py
│   ├── email_alert.py
│   └── database.py
│
├── reports/
│   ├── anomaly_report.csv
│   ├── business_anomaly_explanations.csv
│   └── trend charts
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/darshanmekhe/Business-Anomaly-Agent.git
```

### 2. Navigate to the Project Folder

```bash
cd Business-Anomaly-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your web browser.

## Email Alert Configuration

To enable email notifications, create a `.env` file in the project root directory.

Add the following configuration:

```env
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECEIVER=receiver_email@gmail.com
```

Use a Gmail App Password rather than your regular Gmail password.

**Important:** Never upload your `.env` file or email credentials to GitHub.

## Dashboard Modules

The Streamlit application includes:

1. Overview
2. Business Trends
3. Anomaly Detection
4. AI Insights
5. Database History
6. Reports
7. Email Alerts

## Project Objectives

- Automate business performance monitoring.
- Detect unusual business metric variations.
- Identify potential business risks at an early stage.
- Provide understandable explanations of detected anomalies.
- Maintain historical anomaly records.
- Notify users about critical business anomalies.

## Future Enhancements

- Integrate real-time business data sources.
- Introduce advanced AI-based anomaly explanations using Large Language Models (LLMs).
- Improve anomaly detection using additional machine learning models.
- Deploy the dashboard to a cloud platform.
- Add automated scheduled monitoring and notifications.

## Author

**Darshan Mekhe**

GitHub: [darshanmekhe](https://github.com/darshanmekhe)

---

*Developed as a portfolio project to demonstrate Python programming, data analytics, machine learning, data visualization, database management, and automation skills.*