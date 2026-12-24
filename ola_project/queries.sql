-- 1. All successful bookings
SELECT * FROM ola WHERE Booking_Status = 'Success';

-- 2. Average ride distance for each vehicle type (successful rides)
SELECT Vehicle_Type, ROUND(AVG(Ride_Distance), 2) AS Avg_Distance
FROM ola WHERE Booking_Status = 'Success' GROUP BY Vehicle_Type ORDER BY Avg_Distance DESC;

-- 3. Total rides cancelled by customers
SELECT COUNT(*) AS Cancelled_By_Customer FROM ola WHERE Booking_Status = 'Canceled by Customer';

-- 4. Top 5 customers by number of rides booked
SELECT Customer_ID, COUNT(*) AS Total_Rides
FROM ola GROUP BY Customer_ID ORDER BY Total_Rides DESC, Customer_ID LIMIT 5;

-- 5. Rides cancelled by drivers for personal and car-related issues
SELECT COUNT(*) AS Cancelled_Count FROM ola
WHERE Canceled_Rides_by_Driver = 'Personal & Car related issue';

-- 6. Maximum and minimum driver ratings for Prime Sedan
SELECT MAX(Driver_Ratings) AS Max_Rating, MIN(Driver_Ratings) AS Min_Rating
FROM ola WHERE Vehicle_Type = 'Prime Sedan';

-- 7. All rides paid by UPI
SELECT * FROM ola WHERE Payment_Method = 'UPI';

-- 8. Average customer rating per vehicle type
SELECT Vehicle_Type, ROUND(AVG(Customer_Rating), 2) AS Avg_Customer_Rating
FROM ola GROUP BY Vehicle_Type ORDER BY Avg_Customer_Rating DESC;

-- 9. Total booking value of successful rides
SELECT SUM(Booking_Value) AS Total_Success_Value FROM ola WHERE Booking_Status = 'Success';

-- 10. All incomplete rides with the reason
SELECT Booking_ID, Incomplete_Rides_Reason FROM ola WHERE Incomplete_Rides = 'Yes';
