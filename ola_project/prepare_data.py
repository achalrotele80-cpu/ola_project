"""Clean the raw Excel file and save it as CSV (for Power BI) and SQLite (for SQL)."""
import sqlite3
import pandas as pd

df = pd.read_excel("data/OLA_DataSet.xlsx", sheet_name="July")
df = df.drop(columns=["Vehicle Images", "Time"])  # Date already holds the time
df = df.drop_duplicates(subset="Booking_ID")

# Blank reasons mean "does not apply". Ratings and TAT stay empty so averages stay correct.
for col in ["Canceled_Rides_by_Customer", "Canceled_Rides_by_Driver", "Incomplete_Rides_Reason"]:
    df[col] = df[col].fillna("Not Applicable")
df["Incomplete_Rides"] = df["Incomplete_Rides"].fillna("Not Applicable")
df["Payment_Method"] = df["Payment_Method"].fillna("Not Paid")

# Derived features
df["Ride_Date"] = df["Date"].dt.strftime("%Y-%m-%d")
df["Hour"] = df["Date"].dt.hour
df["Day_Name"] = df["Date"].dt.day_name()
df["Date"] = df["Date"].dt.strftime("%Y-%m-%d %H:%M:%S")

df.to_csv("data/ola_clean.csv", index=False)
with sqlite3.connect("data/ola.db") as con:
    df.to_sql("ola", con, if_exists="replace", index=False)
print(f"Saved {len(df):,} rows")
