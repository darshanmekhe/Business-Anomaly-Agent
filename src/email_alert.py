
import os
import sqlite3
import smtplib
import pandas as pd

from pathlib import Path
from email.message import EmailMessage
from dotenv import load_dotenv


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "business_anomalies.db"
REPORT_PATH = BASE_DIR / "reports" / "business_anomaly_explanations.csv"

# Load Gmail credentials
load_dotenv(BASE_DIR / ".env")


def send_critical_alerts():

    conn = None

    try:
        # Get email credentials
        sender = os.getenv("EMAIL_SENDER")
        password = os.getenv("EMAIL_PASSWORD")
        receiver = os.getenv("EMAIL_RECEIVER")

        if not sender or not password or not receiver:
            return False, "Email credentials are missing. Check your .env file."

        # Check report availability
        if not REPORT_PATH.exists():
            return False, "Anomaly report not found. Run analysis first."

        # Load anomaly report
        report = pd.read_csv(REPORT_PATH)

        critical = report[
            report["Severity"].astype(str).str.strip() == "Critical"
        ].copy()

        if critical.empty:
            return False, "No Critical anomalies found."

        # Standardize date format
        critical["Date"] = pd.to_datetime(
            critical["Date"]
        ).dt.strftime("%Y-%m-%d")

        # Connect to SQLite
        conn = sqlite3.connect(DB_PATH)

        # Create email history table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS email_alert_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                metric TEXT NOT NULL,
                sent_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(date, metric)
            )
        """)

        conn.commit()

        # Retrieve previously emailed anomalies
        sent_records = pd.read_sql_query(
            "SELECT date, metric FROM email_alert_log",
            conn
        )

        # Match column names
        sent_records.rename(
            columns={
                "date": "Date",
                "metric": "Metric"
            },
            inplace=True
        )

        if not sent_records.empty:

            sent_records["Date"] = pd.to_datetime(
                sent_records["Date"]
            ).dt.strftime("%Y-%m-%d")

            # Remove already emailed anomalies
            critical = critical.merge(
                sent_records,
                on=["Date", "Metric"],
                how="left",
                indicator=True
            )

            critical = critical[
                critical["_merge"] == "left_only"
            ].drop(columns=["_merge"])

        # Stop if all anomalies were already emailed
        if critical.empty:
            return False, "All Critical anomalies have already been emailed."

        # Prepare email message
        message = EmailMessage()

        message["Subject"] = (
            f"Business Alert: {len(critical)} New Critical Anomalies"
        )

        message["From"] = sender
        message["To"] = receiver

        body = """
BUSINESS ANOMALY DETECTION SYSTEM
================================

New Critical business anomalies have been detected.

"""

        for _, row in critical.iterrows():

            body += f"""
Date: {row['Date']}
Metric: {row['Metric']}
Actual Value: {row['Actual_Value']}
Expected Value: {row['Expected_Value']}
Percentage Change: {row['Percentage_Change']}%
Direction: {row['Direction']}

Explanation:
{row['AI_Summary']}

----------------------------------------
"""

        body += """
Please review these business anomalies.

This is an automated notification.
"""

        message.set_content(body)

        # Send email using Gmail SMTP
        with smtplib.SMTP_SSL(
            "smtp.gmail.com", 465, timeout=30
        ) as server:

            server.login(sender, password)
            server.send_message(message)

        # Record anomalies only after successful email delivery
        for _, row in critical.iterrows():

            conn.execute("""
                INSERT OR IGNORE INTO email_alert_log
                (date, metric)
                VALUES (?, ?)
            """, (
                row["Date"],
                row["Metric"]
            ))

        conn.commit()

        return True, (
            f"Successfully emailed {len(critical)} new Critical anomalies!"
        )

    except Exception as e:

        return False, f"Email alert failed: {str(e)}"

    finally:

        if conn is not None:
            conn.close()
