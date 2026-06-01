import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(
    str(ROOT_DIR)
)

from analytics.zone_analytics import ZoneAnalytics
from analytics.zone_dwell_engine import ZoneDwellEngine


class InsightEngine:

    def generate_insights(self):

        zone_data = (
            ZoneAnalytics()
            .get_zone_data()
        )

        dwell_data = (
            ZoneDwellEngine()
            .calculate_dwell()
        )

        best_zone = max(
            zone_data,
            key=zone_data.get
        )

        worst_zone = min(
            zone_data,
            key=zone_data.get
        )

        return {

            "bestZone": {

                "name":
                best_zone,

                "visitors":
                zone_data[
                    best_zone
                ],

                "avgDwell":
                dwell_data
                .get(
                    best_zone,
                    {}
                )
                .get(
                    "avgDwellTime",
                    0
                )
            },

            "worstZone": {

                "name":
                worst_zone,

                "visitors":
                zone_data[
                    worst_zone
                ],

                "avgDwell":
                dwell_data
                .get(
                    worst_zone,
                    {}
                )
                .get(
                    "avgDwellTime",
                    0
                )
            }
        }


if __name__ == "__main__":

    engine = InsightEngine()

    print(
        engine.generate_insights()
    )