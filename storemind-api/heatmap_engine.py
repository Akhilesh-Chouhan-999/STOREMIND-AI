import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from analytics.zone_assignment_engine import ZoneAssignmentEngine


class HeatmapEngine:

    def get_heatmap(self):
        engine = ZoneAssignmentEngine()
        zone_counts = engine.assign_zones()

        if not zone_counts:
            return {
                "Faces Canada": 0,
                "Lakme": 0,
                "Maybelline": 0,
                "Good Vibes": 0,
                "DERMDOC": 0,
                "COSRX": 0
            }

        max_count = max(zone_counts.values())

        # We normalize the maximum value to 30, matching frontend's expectations (score * 3%)
        normalized_scores = {}
        for zone in ["Faces Canada", "Lakme", "Maybelline", "Good Vibes", "DERMDOC", "COSRX"]:
            count = zone_counts.get(zone, 0)
            score = round((count / max_count) * 30, 1) if max_count > 0 else 0.0
            normalized_scores[zone] = score

        return normalized_scores


if __name__ == "__main__":
    engine = HeatmapEngine()
    print(engine.get_heatmap())