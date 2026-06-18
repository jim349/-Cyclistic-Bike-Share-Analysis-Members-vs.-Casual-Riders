# -Cyclistic-Bike-Share-Analysis-Members-vs.-Casual-Riders
Cyclistic, a Chicago-based bike-share program, sells two types of passes: annual memberships and single-ride/full-day passes (casual riders). The marketing team wants to understand how the two groups use the service differently, in order to design a campaign that converts more casual riders into annual members — a cheaper, more reliable revenue.
🚲 Cyclistic Bike-Share Analysis: Members vs. Casual Riders
How riding behavior differs between annual members and casual riders — and what that means for converting casual riders into members.
![<img width="2099" height="1349" alt="dashboard" src="https://github.com/user-attachments/assets/97a982b7-c1c5-44df-a8b0-01c0fbf93c61" />
](images/dashboard.png)
---
📌 Business Problem
Cyclistic, a Chicago-based bike-share program, sells two types of passes: annual memberships and single-ride/full-day passes (casual riders). The marketing team wants to understand how the two groups use the service differently, in order to design a campaign that converts more casual riders into annual members — a cheaper, more reliable revenue stream than one-off purchases.
This analysis answers one core question:
> **How do annual members and casual riders use Cyclistic bikes differently?**
---
🛠️ Tools & Process
Stage	Tool
Data storage & querying	Google BigQuery (SQL)
Data cleaning & transformation	SQL, Python (pandas)
Visualization & dashboard	Tableau Public
Presentation	PowerPoint
The original dashboard was built from Cyclistic's full historical trip data (2019 Q1 – 2020 Q1, ~4.24M rides) using BigQuery/SQL. This repo includes a Python reproduction of the cleaning and aggregation logic (`clean_and_analyze.py`) against one quarter of raw data (`2020_Q1.csv`, ~427K rides) so the process is transparent and reproducible end-to-end, from raw CSV to summary tables.
---
🧹 Data Cleaning Steps
Parsed `start_time` / `end_time` into datetime objects.
Derived `ride_length` (minutes) and `day_of_week` for each trip.
Removed rows with missing destination station data (incomplete trips).
Removed rides with invalid duration — ≤ 0 minutes (system/test entries) or > 24 hours (bikes not properly docked, a known data quality issue in the source system).
Aggregated into four summary views matching the dashboard: by rider type, by day of week, by rider type × day, and average ride length by rider type × day.
See `clean_and_analyze.py` for the full, commented script.
---
📊 Key Insights
Casual riders take much longer trips. Casual riders average ~37 minutes per ride versus ~11.5 minutes for members — over 3x longer — suggesting casual usage is recreational, while member usage is routine (likely commuting).
Members drive the overwhelming majority of volume. Members account for roughly 89% of all rides in the analyzed quarter, confirming that annual memberships are the primary engine of system usage.
Casual ridership skews toward weekends. Casual ride counts and durations both spike on Saturday and Sunday, while member activity stays relatively flat and high on weekdays — a clear behavioral split between leisure and commute usage.
Tuesday is the single busiest day overall, driven mostly by member commuting activity.
(Note: the dashboard's headline figures — 4.24M total rides, 18.1 min average — reflect the full 2019 Q1–2020 Q1 dataset queried in BigQuery. The Python script in this repo reproduces the same logic on the publicly shared Q1 2020 slice, and shows the same directional patterns.)
---
💡 Recommendations
Launch a weekend-focused membership campaign. Target casual riders with messaging that highlights cost savings of annual membership for frequent leisure/weekend riding.
Use behavior-triggered marketing. Send personalized membership offers and free-trial incentives to casual riders immediately after long-duration rides, via the mobile app.
Test a "weekend-only" or hybrid membership tier for riders whose usage pattern is leisure-driven rather than commute-driven, as a lower-friction conversion step toward full annual membership.
---
📁 Repo Structure
```
├── clean_and_analyze.py            # Cleaning + aggregation script
├── 2020_Q1.csv                     # Raw source data (sample quarter)
├── data/
│   ├── cleaned_trips.csv
│   ├── summary_by_rider_type.csv
│   ├── summary_by_day.csv
│   ├── summary_by_type_and_day.csv
│   └── summary_avg_length_by_type_and_day.csv
├── images/
│   └── dashboard.png               # Tableau Public dashboard export
└── README.md
```
---
🔗 Links
Interactive Dashboard: [https://public.tableau.com/views/cyclistcasestudyrelationshipbetweencasualandmembers/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link]
Presentation Deck: [https://docs.google.com/presentation/d/1jhLIxyn8_hnKbjcKGKkMi7lhGjCG5tcpFF_r4lN8Y6o/edit?usp=sharing]
Connect with me: [www.linkedin.com/in/jimie-idiong-082620299]
---
Data Source: Cyclistic Historical Trip Data (2019 Q1 – 2020 Q1), based on the publicly available Divvy bike-share dataset.
