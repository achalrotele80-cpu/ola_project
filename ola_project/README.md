# Ola Ride Insights

## Run (VS Code terminal)
    python -m venv .venv
    .venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    python prepare_data.py
    streamlit run app.py

## Power BI (Power BI Desktop, Windows)
Get data > Text/CSV > data/ola_clean.csv > Load.

Measures (Modeling > New measure, one at a time):

    Total Bookings = COUNTROWS(ola_clean)
    Success Value = CALCULATE(SUM(ola_clean[Booking_Value]), ola_clean[Booking_Status] = "Success")
    Total Value = SUM(ola_clean[Booking_Value])
    Success Distance = CALCULATE(SUM(ola_clean[Ride_Distance]), ola_clean[Booking_Status] = "Success")
    Avg Distance = CALCULATE(AVERAGE(ola_clean[Ride_Distance]), ola_clean[Booking_Status] = "Success")

| Page | Visual | Fields |
|---|---|---|
| Overall | Line chart | Ride_Date (not the hierarchy), Total Bookings |
| Overall | Donut | Booking_Status, Total Bookings |
| Vehicle Type | Table | Vehicle_Type, Total Value, Success Value, Avg Distance, Success Distance |
| Vehicle Type | Bar, Top N = 5 | Vehicle_Type, Success Distance |
| Revenue | Column (filter out Not Paid) | Payment_Method, Success Value |
| Revenue | Table, Top N = 5 by Success Value | Customer_ID, Success Value |
| Revenue | Column | Ride_Date, Success Distance |
| Cancellation | Two donuts (filter out Not Applicable) | each Canceled_Rides_by_... column, Total Bookings |
| Ratings | Column | Driver_Ratings, Total Bookings |
| Ratings | Clustered bar | Vehicle_Type, average of Customer_Rating and of Driver_Ratings |

Add a Ride_Date slicer on each page, and page navigator buttons (Insert > Buttons > Navigator).
To embed: Publish, then File > Embed report > Publish to web, and paste the link into app.py.
Publish to web makes the report public and may be disabled by your organisation.

## Key insights (July 2024, 103,024 bookings)
- 62.1% of bookings succeed. Drivers cancel 17.9%, customers 10.2%, and 9.8% find no driver.
- Top driver reason: personal and car issues (6,542). Action: track repeat cancellers and check vehicle readiness.
- Top customer reason: driver not moving towards pickup (3,175). Action: alert or reassign idle drivers.
- Successful revenue is ₹3.51 crore: cash about 55%, UPI about 40%. Action: offer UPI incentives.
- Auto trips average about 10 km, against about 25 km for other types.
- 3,926 successful rides (6.1%) were marked incomplete.
- Hourly demand is nearly flat (4,176 to 4,408 bookings per hour of day over the month), so there is no clear peak.

## Limits
- One month of data, with no surge-price field, so surge effectiveness cannot be measured.
- "Successful" means Booking_Status = Success, which includes rides marked incomplete.
