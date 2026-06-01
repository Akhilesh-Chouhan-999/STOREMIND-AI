# StoreMind AI – Project Context (June 2026)

## Project Goal

Build an AI-powered retail analytics platform for the Purplle Tech Challenge.

The system combines:

1. CCTV video analytics
2. Person detection and tracking
3. Visitor/session analytics
4. Zone analytics
5. Shelf attention analytics
6. POS sales analytics
7. Business insights dashboard

---

# Tech Stack

## Backend

Python
FastAPI
YOLOv8n
ByteTrack
OpenCV

## Frontend

React
Vite
Recharts

---

# Current Project Structure

storemind-ai/

backend/
docs/

frontend/

ai-service/

---

# Important Dataset Locations

## Video Files

ai-service/data/

Contains:

CAM 1.mp4
CAM 2.mp4
CAM 3.mp4
CAM 4.mp4
CAM 5.mp4

Current tracking work is based on:

CAM 3.mp4

---

## POS Dataset

Location:

ai-service/data/pos/

File:

Brigade_Bangalore_10_April_26 (1)bc6219c.csv

Important:

This exact filename is currently hardcoded in analytics engines.

Columns include:

order_id
brand_name
product_name
qty
GMV
NMV
store_name
city

etc.

Total rows:

102 rows including header

---

# Detection Pipeline

## File

tracker/byte_tracker.py

Purpose:

YOLOv8 person detection

ByteTrack tracking

Event generation

Current output:

outputs/events/events.json

---

# Event Format

Current events contain:

eventType
trackId
cameraId
frameNumber
timestamp
x
y

Example:

{
"eventType":"DETECTION",
"trackId":36,
"cameraId":"CAM_3",
"frameNumber":3345,
"timestamp":111.61,
"x":693,
"y":977
}

---

# Coordinate Range

Generated from:

analytics/debug_coordinates.py

Output:

MIN X = 254
MAX X = 1830

MIN Y = 108
MAX Y = 1026

Used for zone creation.

---

# Zone Analytics

## Zone Assignment

File:

analytics/zone_assignment_engine.py

Current output:

{
"COSRX":946,
"DERMDOC":473,
"Faces Canada":2325,
"Lakme":293,
"Good Vibes":8
}

These are tracked detections assigned to shelf zones.

---

# Zone Dwell Analytics

File:

analytics/zone_dwell_engine.py

Current output:

{
"COSRX":{"visitors":39,"avgDwellTime":1.02},
"DERMDOC":{"visitors":27,"avgDwellTime":0.67},
"Faces Canada":{"visitors":6,"avgDwellTime":13.72},
"Lakme":{"visitors":2,"avgDwellTime":5.14},
"Good Vibes":{"visitors":1,"avgDwellTime":0.23}
}

---

# Metrics Analytics

File:

metrics/metrics_engine.py

Current output:

{
"totalVisitors":53,
"avgDwellTime":2.83,
"totalSessionTime":149.97
}

---

# Funnel Analytics

File:

analytics/funnel_engine.py

Current output:

{
"visitors":53,
"transactions":24,
"conversionRate":45.28
}

Formula:

transactions / visitors

---

# Brand Revenue Analytics

File:

analytics/brand_analytics.py

Current output:

{
"Faces Canada":20933,
"NY Bae":3070,
"Good Vibes":2871,
"DERMDOC":2340,
"COSRX":2300,
"Maybelline":2017,
"Round Lab":1799,
"Beauty of Joseon":1420,
"Bare Anatomy":1324,
"Lakme":1155
}

---

# Conversion Analytics

File:

analytics/conversion_engine.py

Output:

{
"transactions":24,
"totalRevenue":44920,
"avgBasketValue":1871.67
}

---

# Shelf Heatmap Analytics

File:

analytics/heatmap_engine.py

Output:

{
"Faces Canada":23,
"Lakme":12,
"Maybelline":18,
"Good Vibes":31,
"DERMDOC":14,
"COSRX":9
}

Currently mocked/demo values.

---

# Insight Engine

File:

analytics/insight_engine.py

Output:

{
"bestZone":{
"name":"Faces Canada",
"visitors":2325,
"avgDwell":13.72
},

"worstZone":{
"name":"Good Vibes",
"visitors":8,
"avgDwell":0.23
}
}

---

# Dashboard V2 Engine

File:

analytics/dashboard_v2_engine.py

Output structure:

{
"metrics":{},
"funnel":{},
"conversion":{},
"topBrands":{},
"zoneAnalytics":{},
"zoneDwell":{},
"heatmap":{}
}

This is the main API payload used by the frontend.

---

# API Status

File:

api/main.py

Current endpoints:

/
/health
/dashboard
/zone-analytics
/heatmap
/zone-dwell
/conversion
/dashboard-v2
/insights

---

# Frontend Status

Framework:

React + Vite

Main page:

frontend/src/pages/Dashboard.jsx

Current Components:

StatCard.jsx

ZoneChart.jsx

HeatmapChart.jsx

ZoneDwellChart.jsx

InsightsPanel.jsx

StoreHealthCard.jsx

TopBrandsChart.jsx

---

# Dashboard Features Completed

✓ Visitors

✓ Avg Dwell Time

✓ Transactions

✓ Conversion Rate

✓ Revenue

✓ Avg Basket Value

✓ Top Brands Revenue

✓ Zone Visitors

✓ Shelf Attention Heatmap

✓ Zone Dwell Time

✓ Best Zone

✓ Needs Attention Zone

✓ Executive Summary

✓ Store Health Score

---

# Important Errors Encountered

## Module Import Error

Error:

ModuleNotFoundError: No module named 'metrics'

Fix:

Add ROOT_DIR path to sys.path.

---

## Zone Module Error

Error:

ModuleNotFoundError: No module named 'zones'

Fix:

Add project root to sys.path.

---

## React Backend Error

Error:

Failed to connect to backend

Cause:

Incorrect API URL.

Fixed by correcting axios base URL.

---

# Remaining Work

## High Priority

README.md

Must include:

Problem Statement

Architecture

Tech Stack

Features

Installation

API Endpoints

Screenshots

Future Scope

---

DESIGN.md

Architecture explanation.

---

CHOICES.md

Engineering decisions.

---

Dockerfile

---

docker-compose.yml

---

# Optional Improvements

Entry vs Exit counting

Staff filtering

Real shelf heatmap

Multiple camera aggregation

Zone editor UI

Live dashboard updates

Retail recommendation engine

Product placement suggestions

---

# Submission Readiness

Backend:
90%

Frontend:
85%

Analytics:
90%

Documentation:
30%

Overall:
80–85%

Main remaining work is documentation and deployment readiness, not analytics.
