import json
from pathlib import Path

class MetricsEngine:

    def __init__(
        self,
        session_file=None
    ):
        if session_file is None:
            self.session_file = Path(__file__).resolve().parent.parent / "outputs/events/session_events.json"
        else:
            self.session_file = Path(session_file)


    def calculate_metrics(self):

        with open(
            self.session_file,
            "r"
        ) as f:

            sessions = json.load(f)

        # Operational heuristics to handle edge cases:
        # 1. Staff Filtering: Shoppers staying longer than 300 seconds are classified as store staff and filtered out.
        # 2. Noise Filtering: Bounding box flickers lasting less than 0.5 seconds are filtered out as tracking noise.
        customer_sessions = [
            s for s in sessions
            if 0.5 <= s["duration"] <= 300.0
        ]
        
        staff_sessions = [
            s for s in sessions
            if s["duration"] > 300.0
        ]

        total_visitors = len(
            customer_sessions
        )

        total_duration = sum(
            session["duration"]
            for session in customer_sessions
        )

        avg_dwell_time = 0

        if total_visitors:

            avg_dwell_time = round(
                total_duration /
                total_visitors,
                2
            )

        metrics = {

            "totalVisitors":
                total_visitors,

            "avgDwellTime":
                avg_dwell_time,

            "totalSessionTime":
                round(
                    total_duration,
                    2
                ),
            
            "staffCount":
                len(staff_sessions)
        }

        return metrics



if __name__ == "__main__":

    engine = MetricsEngine()

    metrics = (
        engine.calculate_metrics()
    )

    print(metrics)