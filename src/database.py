
import sqlite3
import pandas as pd
from pathlib import Path

# Database location: main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "business_anomalies.db"


def create_database():
    """Create the database and anomaly table."""

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS anomalies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            metric TEXT,
            actual_value REAL,
            expected_value REAL,
            z_score REAL,
            direction TEXT,
            detection_method TEXT,
            severity TEXT,
            percentage_change REAL,
            explanation TEXT,
            ai_summary TEXT,
            UNIQUE(date, metric, detection_method)
        )
    """)

    conn.commit()
    conn.close()

    print("Database and table created successfully!")


def save_anomalies(report):
    """Store detected anomalies in SQLite."""

    conn = sqlite3.connect(DB_PATH)

    saved_count = 0

    for _, row in report.iterrows():

        cursor = conn.execute("""
            INSERT OR IGNORE INTO anomalies (
                date, metric, actual_value, expected_value,
                z_score, direction, detection_method,
                severity, percentage_change, explanation, ai_summary
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            pd.to_datetime(row["Date"]).strftime("%Y-%m-%d"),
            row["Metric"],
            row["Actual_Value"],
            row["Expected_Value"],
            row["Z_Score"],
            row["Direction"],
            row["Detection_Method"],
            row["Severity"],
            row["Percentage_Change"],
            row["Business_Explanation"],
            row["AI_Summary"]
        ))

        saved_count += cursor.rowcount

    conn.commit()
    conn.close()

    print(f"{saved_count} new anomalies saved to database.")


def get_anomalies():
    """Retrieve all stored anomalies."""

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM anomalies ORDER BY date DESC",
        conn
    )

    conn.close()

    return df


def get_anomaly_count():
    """Return total number of stored anomalies."""

    conn = sqlite3.connect(DB_PATH)

    count = conn.execute(
        "SELECT COUNT(*) FROM anomalies"
    ).fetchone()[0]

    conn.close()

    return count


# Run database operations
if __name__ == "__main__":

    create_database()

    report_path = BASE_DIR / "reports" / "business_anomaly_explanations.csv"

    report = pd.read_csv(report_path)

    save_anomalies(report)

    stored_data = get_anomalies()

    print("\n========== DATABASE RESULTS ==========")
    print(stored_data.head(10).to_string(index=False))

    print("\nTotal anomalies stored:", get_anomaly_count())
