# StoreMind AI – Architecture & System Design

This document details the system design, components, and data flow of **StoreMind AI**, an end-to-end retail analytics platform. The platform converts raw CCTV video streams into actionable business intelligence by combining computer vision tracking with POS transaction logs.

---

## 1. System Architecture Overview

StoreMind AI uses a decoupled, event-driven architecture consisting of three main tiers:
1. **The Computer Vision Pipeline (Offline/Batch/Stream Processing)**: Runs YOLOv8 and ByteTrack to track people and write structured events.
2. **The Analytics & API Server (FastAPI Backend)**: Aggregates detection logs and integrates them with Point-of-Sale (POS) logs to calculate business metrics.
3. **The Business Intelligence Dashboard (React + Vite)**: Renders the analytical insights in a responsive, modern glassmorphic dark-mode UI.

```mermaid
graph TD
    %% Video Pipeline
    Video["CCTV Video (CAM 3.mp4)"] --> YOLO["YOLOv8 Person Detection"]
    YOLO --> Tracker["ByteTrack Multi-Object Tracking"]
    Tracker --> EvtGen["Event Generator"]
    EvtGen -->|Buffered Write| EvtFile[("events.json")]
    
    %% Session Engine
    EvtFile --> SessEng["Session Engine"]
    SessEng --> SessFile[("session_events.json")]

    %% Backend API
    SessFile --> Backend["FastAPI Backend Services"]
    POS[("POS Sales Dataset (CSV)")] --> Backend
    EvtFile --> Backend
    
    %% Engines
    Backend --> ZoneEng["Zone Assignment Engine"]
    Backend --> DwellEng["Zone Dwell Engine"]
    Backend --> BrandEng["Brand Revenue Engine"]
    Backend --> MetricEng["Metrics & Funnel Engine"]
    
    %% Frontend
    ZoneEng --> API["FastAPI Endpoints"]
    DwellEng --> API
    BrandEng --> API
    MetricEng --> API
    
    API -->|REST API Requests| FE["React Vite Dashboard"]
```

---

## 2. Core Components

### 2.1 Detection and Tracking Pipeline (`byte_tracker.py`)
- **YOLOv8 (n)**: Detects persons (`class 0`) in each video frame.
- **ByteTrack**: Performs high-performance bounding-box association across frames, assigning persistent `track_id`s to visitors even during temporary occlusions or camera overlaps.
- **Event Generator**: Translates tracked trajectories into a unified event format and buffers them in memory, flushing to `events.json` at execution completion to minimize disk write cycles.

### 2.2 Session and Metric Engines
- **Session Engine (`session_engine.py`)**: Analyzes detection intervals for each `track_id`. It identifies:
  - `firstSeen`: Start timestamp of the visitor's session.
  - `lastSeen`: Exit timestamp of the visitor's session.
  - `duration`: Calculated stay duration (`lastSeen - firstSeen`).
  Saves the consolidated sessions into `session_events.json`.
- **Metrics Engine (`metrics_engine.py`)**: Computes total store visits, cumulative session time, and average dwell time of shoppers.

### 2.3 Zone Analytics Engine
The physical retail space is partitioned into coordinate-based virtual zones mapped directly to cosmetic brands in the Purplle store:
- **Faces Canada**: `[250, 100, 750, 550]`
- **Maybelline**: `[750, 100, 1200, 550]`
- **DERMDOC**: `[1200, 100, 1830, 550]`
- **Lakme**: `[250, 550, 750, 1026]`
- **Good Vibes**: `[750, 550, 1200, 1026]`
- **COSRX**: `[1200, 550, 1830, 1026]`

- **Zone Assignment Engine (`zone_assignment_engine.py`)**: Looks up visitor coordinates `(x, y)` at each timestamp and associates them with a spatial zone.
- **Zone Dwell Engine (`zone_dwell_engine.py`)**: Determines how much time each unique visitor spends in a brand's shelf space. It uses the first and last timestamps of the visitor within that specific zone's bounding box.

### 2.4 POS Sales Integration
- **Conversion Engine (`conversion_engine.py`)**: Loads real transaction data from the POS dataset. By extracting unique `invoice_number` values, it computes:
  - Total sales revenue (GMV).
  - Average basket size (Total Revenue / Total Invoices).
- **Funnel Engine (`funnel_engine.py`)**: Links visitors (from computer vision) to transactions (from POS logs) to determine the store's conversion rate.

### 2.5 Anomaly Detection Engine (`anomaly_detector.py`)
- **Operational Auditing**: Runs heuristics comparing traffic, average dwell times, and sales receipts.
- **Dwell-to-Revenue Check**: Highlights friction points where customer interest (dwell time) does not convert to purchases.
- **Dead-Zone Check**: Flags shelves getting critically low visitors relative to high-traffic areas.
- **Ghost Sales Validation**: Detects if POS revenue is logged for brand counters where tracking detects zero shopper interactions.


---

## 3. Data Schema Specifications

### 3.1 Raw Detection Event (`events.json`)
```json
{
  "eventType": "DETECTION",
  "trackId": 36,
  "cameraId": "CAM_3",
  "frameNumber": 3345,
  "timestamp": 111.61,
  "x": 693,
  "y": 977
}
```

### 3.2 Session Event (`session_events.json`)
```json
{
  "eventType": "SESSION",
  "trackId": 36,
  "firstSeen": 80.12,
  "lastSeen": 111.61,
  "duration": 31.49
}
```

### 3.3 POS Transaction Row (CSV)
- `order_id`: Unique identifier for each order.
- `invoice_number`: Unique invoice identifier (used for transaction count).
- `brand_name`: Brand of the sold product (NY Bae, Faces Canada, Maybelline, etc.).
- `product_name`: Exact item description.
- `qty`: Quantity purchased.
- `GMV`: Gross Merchandise Value.
- `NMV`: Net Merchandise Value.

---

## 4. Key Algorithmic Strategies

### 4.1 Zone Containment
A simple, highly performant 2D bounding box inclusion algorithm determines zone presence:
$$\text{Inside Zone} = (x \ge x_{min}) \land (x \le x_{max}) \land (y \ge y_{min}) \land (y \le y_{max})$$
This allows real-time classification of coordinate events without heavy spatial libraries (e.g. Shapely).

### 4.2 Store Health Scoring
The platform automatically rates store performance by calculating a normalized **Store Health Score** ($S$):
$$S = \min\left(100, \text{conversionRate} + (\text{avgDwellTime} \times 10) + 20\right)$$
- **Score $\ge$ 80**: Excellent performance.
- **60 $\le$ Score $<$ 80**: Good performance.
- **Score $<$ 60**: Needs Improvement / Active merchandiser action.

### 4.3 Shopper Session Filtering (Staff & Noise Heuristics)
To prevent tracking inaccuracies, two validation checks are executed on calculated sessions:
1. **Micro-Entry Filter (Noise)**: Bounding box tracking flickers lasting $< 0.5$ seconds are discarded as sensor noise.
2. **Staff Filtering**: Shopper tracks with a dwell duration exceeding $300$ seconds ($5$ minutes) are classified as store personnel/staff and excluded from customer statistics (visits and conversion calculations).

