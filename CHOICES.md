# StoreMind AI – Engineering Choices & Rationale

This document outlines the core architectural and implementation decisions made during the development of StoreMind AI, along with their justifications and alternatives considered.

---

## 1. Computer Vision & Tracking Stack

### 1.1 Object Detection: YOLOv8n
- **Choice**: Ultralytics YOLOv8 (nano) model (`yolov8n.pt`).
- **Rationale**: Retail environments require high-throughput frame processing. YOLOv8n runs at near real-time speeds on commodity CPU cores and matches or exceeds YOLOv5 accuracy.
- **Alternatives Considered**: 
  - *YOLOv8s/m*: Higher accuracy, but computationally prohibitive for edge deployments without dedicated GPUs.
  - *SSD/Faster R-CNN*: Outdated inference speeds and higher memory footprint.

### 1.2 Multi-Object Tracking: ByteTrack
- **Choice**: ByteTrack tracker (`supervision.sv.ByteTrack()`).
- **Rationale**: ByteTrack works by preserving track associations even when bounding box detection confidence drops (due to occlusion by shelves, other shoppers, or lighting variations). It handles group entries and overlapping trajectories significantly better than simple distance-based trackers (like SORT).
- **Alternatives Considered**:
  - *DeepSORT*: Requires running a secondary appearance-feature extraction network, doubling inference latency.
  - *SORT*: Extremely fast but fragile to occlusions and camera motion.

---

## 2. Event Generation I/O Optimization

### 2.1 File Writing Strategy: In-Memory Buffering & `atexit` Flush
- **Choice**: Events are loaded into memory once on startup, appended to an in-memory list during tracking, and written to disk only when the script completes or crashes (via Python's native `atexit` library).
- **Rationale**: Writing events to `events.json` on *every single frame detection* created a massive I/O bottleneck, freezing the frame processor and risking file corruption. The buffer-and-flush optimization increased the video processing speed by over **50x**.
- **Alternatives Considered**:
  - *SQL Database (SQLite/PostgreSQL)*: High setup overhead for a localized edge service, although suitable for multi-store scaling in the future.

---

## 3. Backend & API Services

### 3.1 Web Framework: FastAPI
- **Choice**: Python FastAPI.
- **Rationale**: Extremely low latency, built-in CORS middleware configuration, automatic Swagger/OpenAPI documentation generation, and high-performance serialization via Pydantic. It enables fast startup times inside lightweight Docker containers.

### 3.2 Anomaly Auditing Engine: Heuristic Auditor
- **Choice**: Rule-based heuristic checking (`AnomalyDetector`).
- **Rationale**: Retail anomaly detection requires deterministic explanations. Using heuristics (comparing dwell-to-revenue ratio, low traffic thresholds, and coordinate mismatches) provides actionable operational recommendations (e.g. "relocate display" or "update shelf coordinates") which statistical models fail to explain clearly.

- **Alternatives Considered**:
  - *Flask*: Lacks native asynchronous routing and validation, requiring additional boilerplate.
  - *Django*: Overly heavy for a metrics-driven microservice.

---

## 4. Frontend Application

### 4.1 Build Tool: Vite
- **Choice**: React + Vite.
- **Rationale**: Sub-second Hot Module Replacement (HMR) and highly optimized Rolldown/Vite builds.
- **Alternatives Considered**:
  - *Create React App (Webpack)*: Deprecated, slow build times, and high dependency weight.

### 4.2 Data Visualization: Recharts
- **Choice**: Recharts Library.
- **Rationale**: Declarative, responsive React components mapped directly to FastAPI json paylods.
- **Alternatives Considered**:
  - *Chart.js / React-Chartjs-2*: Imperative canvas rendering that is harder to align with modern responsive CSS.

---

## 5. System Assumptions & Core Trade-Offs

1. **CPU Execution Priority**: We assume edge retail deployments lack discrete GPUs. The video pipeline defaults to CPU execution and disables OpenCV GUI display rendering (`HEADLESS=true`) to run smoothly inside headless Docker containers.
2. **Visitor-POS Matching**: Sales metrics are mapped to customer counts chronologically and brand-wise, rather than trying to map a specific bounding box track directly to a specific credit card transaction. This simplifies the architecture and preserves shopper privacy.
3. **Session Reset**: Shoppers exiting the camera view for more than 30 frames are considered to have left the store. If they re-enter, a new `trackId` is issued. This is a standard operational trade-off in single-camera analytics.
4. **Staff & Noise Filtering**: Shopper tracks with duration exceeding 300 seconds are classified as store personnel (staff) and excluded from customer metric indices. Very short tracking flickers (< 0.5 seconds) are discarded as video capture noise. This directly addresses re-entry and staff movement edge cases in single-camera retail metrics.

