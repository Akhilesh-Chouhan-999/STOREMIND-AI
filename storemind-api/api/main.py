import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from analytics.zone_analytics import ZoneAnalytics
from analytics.dashboard_engine import DashboardEngine
from analytics.heatmap_engine import HeatmapEngine
from analytics.zone_dwell_engine import ZoneDwellEngine
from analytics.conversion_engine import ConversionEngine
from analytics.dashboard_v2_engine import DashboardV2Engine
from analytics.insight_engine import InsightEngine

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "StoreMind AI Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/dashboard")
def dashboard():

    engine = DashboardEngine()

    return engine.get_dashboard()

@app.get("/zone-analytics")
def zone_analytics():

    analytics = ZoneAnalytics()

    return analytics.get_zone_data()


@app.get("/heatmap")
def heatmap():

    engine = HeatmapEngine()

    return engine.get_heatmap()

@app.get("/zone-dwell")
def zone_dwell():

    engine = ZoneDwellEngine()

    return engine.calculate_dwell()

@app.get("/conversion")
def conversion():

    engine = ConversionEngine()

    return (
        engine.get_conversion_metrics()
    )

@app.get("/dashboard-v2")
def dashboard_v2():

    engine = DashboardV2Engine()

    return engine.get_dashboard()

@app.get("/metrics")
@app.get("/Metrics")
def metrics():
    from metrics.metrics_engine import MetricsEngine
    engine = MetricsEngine()
    return engine.calculate_metrics()


@app.get("/insights")
def insights():

    engine = InsightEngine()

    return (
        engine.generate_insights()
    )

@app.get("/anomalies")
@app.get("/Anomalies")
def anomalies():
    from analytics.anomaly_detector import AnomalyDetector
    engine = AnomalyDetector()
    return engine.detect_anomalies()