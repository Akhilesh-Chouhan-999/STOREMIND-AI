import sys
from pathlib import Path
import unittest

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from fastapi.testclient import TestClient
from api.main import app

class TestStoreMindAPI(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "healthy"})

    def test_metrics_endpoint(self):
        response = self.client.get("/metrics")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("totalVisitors", data)
        self.assertIn("avgDwellTime", data)
        self.assertIn("totalSessionTime", data)
        self.assertGreater(data["totalVisitors"], 0)

    def test_metrics_capitalized_endpoint(self):
        response = self.client.get("/Metrics")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("totalVisitors", data)

    def test_dashboard_v2_endpoint(self):
        response = self.client.get("/dashboard-v2")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("metrics", data)
        self.assertIn("funnel", data)
        self.assertIn("conversion", data)
        self.assertIn("topBrands", data)
        self.assertIn("zoneAnalytics", data)
        self.assertIn("zoneDwell", data)
        self.assertIn("heatmap", data)
        self.assertIn("anomalies", data)

    def test_insights_endpoint(self):
        response = self.client.get("/insights")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("bestZone", data)
        self.assertIn("worstZone", data)
        self.assertIn("name", data["bestZone"])
        self.assertIn("name", data["worstZone"])

    def test_anomalies_endpoint(self):
        response = self.client.get("/anomalies")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, list)
        if len(data) > 0:
            self.assertIn("type", data[0])
            self.assertIn("severity", data[0])
            self.assertIn("message", data[0])
            self.assertIn("recommendation", data[0])

if __name__ == "__main__":
    unittest.main()

