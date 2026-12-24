"""Ola Ride Insights - Streamlit app. Run: streamlit run app.py"""
import re
import sqlite3
from pathlib import Path
import pandas as pd
import streamlit as st

POWER_BI_URL = ""  # paste your Power BI embed link here
BASE = Path(__file__).parent

st.set_page_config(page_title="Ola Ride Insights", page_icon="🚕", layout="wide")


@st.cache_data
def load_data():
    with sqlite3.connect(BASE / "data" / "ola.db") as con:
        return pd.read_sql("SELECT * FROM ola", con)


@st.cache_data
def load_queries():
    text = (BASE / "queries.sql").read_text()
    return dict(re.findall(r"-- (\d+\. .+)\n([^;]+);", text))


df = load_data()
st.title("🚕 Ola Ride Insights")

vehicles = st.sidebar.multiselect("Vehicle type", sorted(df.Vehicle_Type.unique()))
first, last = df.Ride_Date.min(), df.Ride_Date.max()
dates = st.sidebar.date_input("Date range", (pd.to_datetime(first), pd.to_datetime(last)),
                              min_value=pd.to_datetime(first), max_value=pd.to_datetime(last))
search = st.sidebar.text_input("Search Booking ID or Customer ID").strip()

if vehicles:
    df = df[df.Vehicle_Type.isin(vehicles)]
if len(dates) == 2:
    df = df[df.Ride_Date.between(str(dates[0]), str(dates[1]))]
if search:
    df = df[df.Booking_ID.str.contains(search, case=False, regex=False)
            | df.Customer_ID.str.contains(search, case=False, regex=False)]
if df.empty:
    st.warning("No rides match these filters.")
    st.stop()

overview, sql_tab, bi_tab = st.tabs(["Overview", "SQL insights", "Power BI"])

with overview:
    ok = df[df.Booking_Status == "Success"]
    a, b, c, d = st.columns(4)
    a.metric("Bookings", f"{len(df):,}")
    b.metric("Success rate", f"{len(ok) / len(df):.1%}")
    c.metric("Revenue (success)", f"₹{ok.Booking_Value.sum():,.0f}")
    d.metric("Avg customer rating", f"{ok.Customer_Rating.mean():.2f}" if len(ok) else "-")
    st.subheader("Rides per day")
    st.line_chart(df.groupby("Ride_Date").size())
    left, right = st.columns(2)
    left.subheader("Booking status")
    left.bar_chart(df.Booking_Status.value_counts())
    right.subheader("Revenue by payment method")
    right.bar_chart(ok.groupby("Payment_Method").Booking_Value.sum())

with sql_tab:
    queries = load_queries()
    name = st.selectbox("Question", list(queries))
    with sqlite3.connect(":memory:") as con:  # filtered data, so filters apply to SQL too
        df.to_sql("ola", con, index=False)
        result = pd.read_sql(queries[name], con)
    st.code(queries[name], language="sql")
    st.caption(f"{len(result):,} rows (showing up to 1,000)")
    st.dataframe(result.head(1000), hide_index=True)
    st.download_button("Download full result", result.to_csv(index=False), "result.csv")

with bi_tab:
    if POWER_BI_URL:
        st.iframe(POWER_BI_URL, height=650)
    else:
        images = sorted((BASE / "screenshots").glob("*.png"))
        if not images:
            st.info("Add dashboard screenshots to the screenshots folder.")
        for image in images:
            st.image(str(image), caption=image.stem[2:].title())
