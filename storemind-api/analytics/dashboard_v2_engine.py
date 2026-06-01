import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(
    str(ROOT_DIR)
)

from metrics.metrics_engine import MetricsEngine

from analytics.funnel_engine import FunnelEngine
from analytics.brand_analytics import BrandAnalytics
from analytics.zone_analytics import ZoneAnalytics
from analytics.zone_dwell_engine import ZoneDwellEngine
from analytics.heatmap_engine import HeatmapEngine
from analytics.conversion_engine import ConversionEngine
from analytics.anomaly_detector import AnomalyDetector


class DashboardV2Engine:

    def get_dashboard(self):

        return {

            "metrics":
            MetricsEngine()
            .calculate_metrics(),

            "funnel":
            FunnelEngine()
            .generate_funnel(),

            "conversion":
            ConversionEngine()
            .get_conversion_metrics(),

            "topBrands":
            BrandAnalytics()
            .get_top_brands(),

            "zoneAnalytics":
            ZoneAnalytics()
            .get_zone_data(),

            "zoneDwell":
            ZoneDwellEngine()
            .calculate_dwell(),

            "heatmap":
            HeatmapEngine()
            .get_heatmap(),

            "anomalies":
            AnomalyDetector()
            .detect_anomalies()
        }


if __name__ == "__main__":

    engine = DashboardV2Engine()

    result = (
        engine.get_dashboard()
    )

    print(result)