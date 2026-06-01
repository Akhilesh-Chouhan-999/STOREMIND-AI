import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(
    str(ROOT_DIR)
)

from zones.zone_engine import ZoneEngine


class ZoneAssignmentEngine:

    def __init__(
        self,
        events_file=None
    ):

        self.events_file = Path(events_file) if events_file is not None else ROOT_DIR / "outputs/events/events.json"

        self.zone_engine = ZoneEngine()


    def assign_zones(self):

        with open(
            self.events_file,
            "r"
        ) as f:

            events = json.load(f)

        zone_counts = {}

        for event in events:

            if (
                event.get("eventType")
                != "DETECTION"
            ):
                continue

            x = event.get("x")

            y = event.get("y")

            if (
                x is None
                or y is None
            ):
                continue

            zone = (
                self.zone_engine
                .get_zone(x, y)
            )

            if zone:

                zone_counts[zone] = (
                    zone_counts.get(
                        zone,
                        0
                    ) + 1
                )

        return zone_counts


if __name__ == "__main__":

    engine = (
        ZoneAssignmentEngine()
    )

    result = (
        engine.assign_zones()
    )

    print(result)