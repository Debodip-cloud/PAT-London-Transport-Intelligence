from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
PROCESSED = Path("data/processed")

PROCESSED.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW / "tfl-journeys-type.csv")

print("Source records:", len(df))

df = df.rename(columns={
    "Period and Financial year": "PeriodID",
    "Reporting Period": "ReportingPeriod",
    "Days in period": "DaysInPeriod",
    "Period beginning": "PeriodStart",
    "Period ending": "PeriodEnd",
    "Bus journeys (m)": "Bus",
    "Underground journeys (m)": "Underground",
    "DLR Journeys (m)": "DLR",
    "Tram Journeys (m)": "Tram",
    "Overground Journeys (m)": "Overground",
    "London Cable Car Journeys (m)": "Cable Car",
    "TfL Rail Journeys (m)": "TfL Rail / Elizabeth Line"
})

df["PeriodStart"] = pd.to_datetime(
    df["PeriodStart"], format="%d-%b-%y"
)

df["PeriodEnd"] = pd.to_datetime(
    df["PeriodEnd"], format="%d-%b-%y"
)

# Preserve original source values
df["SourcePeriodID"] = df["PeriodID"]
df["SourceDaysInPeriod"] = df["DaysInPeriod"]

# Derive UK financial year from reporting start date
fy_start = (
    df["PeriodStart"].dt.year
    - (df["PeriodStart"].dt.month < 4).astype(int)
)

df["FinancialYear"] = (
    (fy_start % 100).astype(str).str.zfill(2)
    + "/"
    + ((fy_start + 1) % 100).astype(str).str.zfill(2)
)

# Reconstruct correct reporting period identifiers
df["PeriodID"] = (
    df["ReportingPeriod"].astype(str).str.zfill(2)
    + "_"
    + df["FinancialYear"]
)

# Calculate inclusive calendar days
df["DaysInPeriod"] = (
    df["PeriodEnd"] - df["PeriodStart"]
).dt.days + 1

print(
    "Corrected period identifiers:",
    (df["SourcePeriodID"] != df["PeriodID"]).sum()
)

print(
    "Reporting day discrepancies:",
    (df["SourceDaysInPeriod"] != df["DaysInPeriod"]).sum()
)

modes = [
    "Bus",
    "Underground",
    "DLR",
    "Tram",
    "Overground",
    "Cable Car",
    "TfL Rail / Elizabeth Line"
]

df = df.melt(
    id_vars=[
    "PeriodID",
    "SourcePeriodID",
    "FinancialYear",
    "ReportingPeriod",
    "DaysInPeriod",
    "SourceDaysInPeriod",
    "PeriodStart",
    "PeriodEnd"
],
    value_vars=modes,
    var_name="TransportMode",
    value_name="JourneysMillions"
)

df["JourneysMillions"] = pd.to_numeric(
    df["JourneysMillions"],
    errors="raise"
)

df["Journeys"] = (
    df["JourneysMillions"] * 1000000
).round().astype("Int64")

df["DailyAverageJourneys"] = (
    df["Journeys"] / df["DaysInPeriod"]
).round(2)

df["DataAvailable"] = df["Journeys"].notna().astype(int)

df["CalendarYear"] = df["PeriodStart"].dt.year

df["StartMonth"] = df["PeriodStart"].dt.month

assert not df.duplicated(
    ["PeriodID", "TransportMode"]
).any(), "Duplicate records detected"

assert df["DaysInPeriod"].gt(0).all()

df = df.sort_values(
    ["PeriodStart", "TransportMode"]
)

output = PROCESSED / "FactPassengerJourneys.csv"

df.to_csv(output, index=False)

print("Transformed records:", len(df))
print("Available observations:", df["Journeys"].notna().sum())
print("Missing observations:", df["Journeys"].isna().sum())
print("Output:", output)

print("\nDATA TRANSFORMATION SUCCESSFUL")