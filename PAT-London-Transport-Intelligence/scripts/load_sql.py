import csv
import pyodbc
from pathlib import Path
from datetime import date
from decimal import Decimal

FILE = Path("data/processed/FactPassengerJourneys.csv")

SERVER = input("Enter SQL Server name: ").strip()
DATABASE = "PAT_TransportDW"

drivers = pyodbc.drivers()

if "ODBC Driver 18 for SQL Server" in drivers:
    driver = "ODBC Driver 18 for SQL Server"
elif "ODBC Driver 17 for SQL Server" in drivers:
    driver = "ODBC Driver 17 for SQL Server"
else:
    raise RuntimeError("SQL Server ODBC driver not found.")

conn = pyodbc.connect(
    f"DRIVER={{{driver}}};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

cursor = conn.cursor()

with FILE.open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

periods = {row["PeriodID"]: row for row in rows}
modes = sorted({row["TransportMode"] for row in rows})

try:
    print("Connected to SQL Server successfully.")

    print("Loading reporting periods...")

    for period_id, row in periods.items():

        cursor.execute("""
            IF NOT EXISTS (
                SELECT 1 FROM dbo.DimReportingPeriod
                WHERE PeriodID = ?
            )
            INSERT INTO dbo.DimReportingPeriod
            (
                PeriodID, SourcePeriodID, FinancialYear,
                ReportingPeriod, PeriodStart, PeriodEnd,
                DaysInPeriod, SourceDaysInPeriod,
                CalendarYear, StartMonth
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            period_id,
            period_id,
            row["SourcePeriodID"],
            row["FinancialYear"],
            int(row["ReportingPeriod"]),
            date.fromisoformat(row["PeriodStart"]),
            date.fromisoformat(row["PeriodEnd"]),
            int(row["DaysInPeriod"]),
            int(row["SourceDaysInPeriod"]),
            int(row["CalendarYear"]),
            int(row["StartMonth"])
        )

    print("Reporting periods processed:", len(periods))

    print("Loading transport modes...")

    for mode in modes:
        cursor.execute("""
            IF NOT EXISTS (
                SELECT 1 FROM dbo.DimTransportMode
                WHERE TransportMode = ?
            )
            INSERT INTO dbo.DimTransportMode (TransportMode)
            VALUES (?)
        """, mode, mode)

    print("Transport modes processed:", len(modes))

    cursor.execute("""
        SELECT PeriodID, PeriodKey
        FROM dbo.DimReportingPeriod
    """)

    period_keys = {
        row[0]: row[1] for row in cursor.fetchall()
    }

    cursor.execute("""
        SELECT TransportMode, ModeKey
        FROM dbo.DimTransportMode
    """)

    mode_keys = {
        row[0]: row[1] for row in cursor.fetchall()
    }

    print("Loading passenger journey facts...")

    for counter, row in enumerate(rows, start=1):

        period_key = period_keys[row["PeriodID"]]
        mode_key = mode_keys[row["TransportMode"]]

        millions = (
            Decimal(row["JourneysMillions"])
            if row["JourneysMillions"] else None
        )

        journeys = (
            int(row["Journeys"])
            if row["Journeys"] else None
        )

        available = int(row["DataAvailable"])

        cursor.execute("""
            IF NOT EXISTS (
                SELECT 1 FROM dbo.FactPassengerJourneys
                WHERE PeriodKey = ? AND ModeKey = ?
            )
            INSERT INTO dbo.FactPassengerJourneys
            (
                PeriodKey, ModeKey, JourneysMillions,
                Journeys, DataAvailable
            )
            VALUES (?, ?, ?, ?, ?)
        """,
            period_key,
            mode_key,
            period_key,
            mode_key,
            millions,
            journeys,
            available
        )

        if counter % 250 == 0:
            print(f"Processed {counter} records...")

    conn.commit()

    print("\nETL COMPLETED SUCCESSFULLY")
    print("Total records processed:", len(rows))

except Exception as error:

    conn.rollback()
    print("ETL FAILED:", error)
    raise

finally:

    cursor.close()
    conn.close()