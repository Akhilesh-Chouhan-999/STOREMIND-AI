# StoreMind AI – Retail Analytics Platform

StoreMind AI is an end-to-end retail intelligence platform built for the Purplle Tech Challenge. It converts raw in-store CCTV camera footage into real-time visitor tracking and shelf engagement analytics, combining them with POS billing datasets to unlock crucial retail KPIs like conversion rate, dwell times, and brand performance.

---

## 1. Problem Statement

Retail stores generate vast amounts of video data through CCTV cameras, but this data is rarely utilized. StoreMind AI bridges the gap between digital signals and store performance by:
- Tracking customers as they walk through different shelf zones.
- Analyzing spatial dwell time to evaluate brand engagement.
- Integrating offline sales data from Point-of-Sale (POS) systems to calculate the conversion funnel.
- Providing an AI-driven, real-time dashboard for store operations and merchandisers.

---

## 2. Architecture & Design

The platform consists of two main components:
- **`backend`**: FastAPI backend services including the OpenCV + YOLOv8 + ByteTrack pipeline, metric calculation engines, and REST endpoints.
- **React Frontend**: A premium, dark-themed responsive dashboard utilizing Vite and Recharts to visualize store health.

For detailed architecture diagrams and schemas, see:
- [DESIGN.md](file:///C:/Users/chouh/OneDrive/Desktop/storemind-ai/DESIGN.md)
- [CHOICES.md](file:///C:/Users/chouh/OneDrive/Desktop/storemind-ai/CHOICES.md)

---

## 3. Tech Stack

- **Computer Vision**: OpenCV, Ultralytics YOLOv8 (nano), Supervision ByteTrack.
- **Backend API**: Python, FastAPI, Uvicorn, Pandas.
- **Frontend App**: React, Vite, Recharts, Axios.
- **Deployment**: Docker, Docker Compose.

---

## 4. Key Features

- **Store Visitor & Session Tracking**: Automatic tracking of visitor counts, session durations, and average dwell times.
- **Virtual Shelf Zones Mapping**: Real-time assignment of customer coordinates to brand shelves (Faces Canada, Lakme, Maybelline, Good Vibes, DERMDOC, COSRX).
- **POS Integration**: Automatic processing of store invoices to compute revenue, average basket value, and top-selling brands.
- **Interactive Shelf Heatmap**: Visualizes user engagement hotspots across different brand shelves.
- **AI Executive Summary & Insights**: Auto-generates highlights on best-performing sections and areas that require merchandiser attention.
- **Store Health Index**: Evaluates store performance using conversion and session metrics.

---

## 5. API Endpoints

FastAPI backend serves the following endpoints:
- `GET /health`: System health status check.
- `GET /metrics` or `GET /Metrics`: Returns visitor count, average dwell time, and total session time.
- `GET /dashboard-v2`: Main aggregation payload powering the frontend charts.
- `GET /zone-analytics`: Visitor counts broken down by brand zones.
- `GET /zone-dwell`: Average stay duration for each shelf zone.
- `GET /heatmap`: Normalized shelf attention scores.
- `GET /insights`: Auto-detected best and worst performing zones.

---

## 6. Installation & Execution

### Prerequisite
Ensure [Docker Desktop](https://www.docker.com/products/docker-desktop/) is installed and running on your system.

### Running with Docker Compose (Recommended)
Run the entire platform without manual environment setups:
```bash
# Clone the repository and navigate to the project root
cd storemind-ai

# Start backend & frontend containers
docker compose up --build
```
Once execution starts:
- **Frontend Dashboard**: Access at [http://localhost:5173](http://localhost:5173)
- **Backend Swagger UI**: Access at [http://localhost:8000/docs](http://localhost:8000/docs)
- **Metrics Health Endpoint**: Access at [http://localhost:8000/metrics](http://localhost:8000/metrics)

---

## 7. Running Video Tracker Manually (Optional)

To manually run the tracking pipeline to process the video input (`CAM 3.mp4`) and regenerate events:

```bash
# Run inside Docker backend container
docker compose exec backend python tracker/byte_tracker.py

# Or run locally using python virtual environment:
cd backend
.\venv\Scripts\activate
pip install -r requirements.txt
python tracker/byte_tracker.py
```
*Note: The script runs headlessly by default inside Docker. Set `HEADLESS=false` locally if you wish to see the tracking window overlay.*

---

## 8. Future Roadmap

1. **Multi-Camera Aggregation**: Deduplicate visitor tracks across overlapping camera fields.
2. **Staff / Employee Filtering**: Use facial recognition or employee uniform color detection to filter out staff movement from metrics.
3. **Interactive Zone Editor**: A GUI overlay that allows store managers to redraw bounding box zones when layout changes occur.
4. **Live Push Notification alerts**: Send instant alerts when queues exceed thresholds or shelves require restocking.
