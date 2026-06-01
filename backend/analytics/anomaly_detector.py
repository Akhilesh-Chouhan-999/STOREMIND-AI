import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from analytics.zone_analytics import ZoneAnalytics
from analytics.zone_dwell_engine import ZoneDwellEngine
from analytics.brand_analytics import BrandAnalytics
from analytics.funnel_engine import FunnelEngine


class AnomalyDetector:

    def detect_anomalies(self):
        anomalies = []

        # 1. Fetch data from other engines
        try:
            zone_data = ZoneAnalytics().get_zone_data()
            dwell_data = ZoneDwellEngine().calculate_dwell()
            brand_sales = BrandAnalytics().get_top_brands()
            funnel_data = FunnelEngine().generate_funnel()
        except Exception as e:
            return [{
                "type": "SYSTEM_ERROR",
                "severity": "high",
                "message": f"Failed to compute metrics for anomaly detection: {str(e)}",
                "recommendation": "Check pipeline database and POS files integrity."
            }]

        # 2. Check Conversion Rate Anomaly
        conv_rate = funnel_data.get("conversionRate", 0)
        if conv_rate < 15:
            anomalies.append({
                "type": "CONVERSION_CRITICAL",
                "severity": "high",
                "message": f"Conversion rate is critically low at {conv_rate}%.",
                "recommendation": "Review price strategies, checkout queue times, or offer store-wide discounts."
            })
        elif conv_rate > 80:
            anomalies.append({
                "type": "CONVERSION_OUTLIER",
                "severity": "medium",
                "message": f"Conversion rate is unusually high at {conv_rate}%.",
                "recommendation": "Verify POS invoicing integration; check for double-counting or batch uploads."
            })

        # 3. Check Shelf Zone Traffic Deadspots (Dead Zones)
        if zone_data:
            max_zone = max(zone_data, key=zone_data.get)
            max_traffic = zone_data[max_zone]
            for zone, traffic in zone_data.items():
                if traffic < 20 and max_traffic > 100:
                    anomalies.append({
                        "type": "ZONE_DEADSPOT",
                        "severity": "medium",
                        "message": f"Shelf zone '{zone}' has critically low traffic ({traffic} visits) compared to '{max_zone}' ({max_traffic} visits).",
                        "recommendation": f"Improve visual merchandising, signage, or relocate the '{zone}' display closer to hot zones."
                    })

        # 4. Check Dwell Time vs Sales Friction (High Interest, Low Purchase)
        for zone, data in dwell_data.items():
            dwell = data.get("avgDwellTime", 0)
            traffic = data.get("visitors", 0)
            sales = brand_sales.get(zone, 0)
            
            # If a zone has high traffic and dwell time, but sales are disproportionately low
            if traffic > 100 and dwell > 5.0 and sales < 1500:
                anomalies.append({
                    "type": "SALES_FRICTION",
                    "severity": "high",
                    "message": f"High engagement but low sales in '{zone}': {traffic} visitors spent {dwell}s on average, but generated only ₹{sales} revenue.",
                    "recommendation": f"Inspect product pricing, shelf stock levels, or product quality at the '{zone}' section."
                })

        # 5. Check Transaction/Visitor Mismatch (Ghost Sales)
        # Sales recorded for brands that have 0 detected traffic in coordinates mapping
        for brand, sales in brand_sales.items():
            if sales > 0 and zone_data.get(brand, 0) == 0:
                anomalies.append({
                    "type": "GHOST_SALES",
                    "severity": "low",
                    "message": f"POS recorded ₹{sales} sales for '{brand}' but 0 visitor interactions were tracked at its shelf zone.",
                    "recommendation": "Update coordinate configuration for the brand shelf or check camera blind spots."
                })

        # Default fallback anomaly if list is empty
        if not anomalies:
            anomalies.append({
                "type": "OPERATIONAL_STABLE",
                "severity": "info",
                "message": "All store operations are within normal parameters. No visual or sales anomalies detected.",
                "recommendation": "Maintain current merchandising layout and price indexes."
            })

        return anomalies


if __name__ == "__main__":
    detector = AnomalyDetector()
    print(detector.detect_anomalies())
