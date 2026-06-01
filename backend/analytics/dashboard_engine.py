from metrics.metrics_engine import MetricsEngine
from analytics.brand_analytics import BrandAnalytics
from analytics.funnel_engine import FunnelEngine


class DashboardEngine:

    def __init__(self):
        self.metrics_engine = MetricsEngine()
        self.brand_engine = BrandAnalytics()
        self.funnel_engine = FunnelEngine()

    def get_dashboard(self):

        metrics = (
            self.metrics_engine
            .calculate_metrics()
        )

        brands = (
            self.brand_engine
            .get_top_brands()
        )

        funnel = (
            self.funnel_engine
            .generate_funnel()
        )

        return {
            "metrics": metrics,
            "funnel": funnel,
            "topBrands": brands
        }