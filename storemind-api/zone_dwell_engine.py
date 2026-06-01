import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(
    str(ROOT_DIR)
)

from zones.zone_engine import ZoneEngine


class ZoneDwellEngine:

    def __init__(
        self,
        events_file=None
    ):

        self.events_file = Path(events_file) if events_file is not None else ROOT_DIR / "outputs/events/events.json"

        self.zone_engine = ZoneEngine()


    def calculate_dwell(self):

        with open(
            self.events_file,
            "r"
        ) as f:

            events = json.load(f)

        zone_data = {}

        track_zone_times = {}

        for event in events:

            if (
                event["eventType"]
                != "DETECTION"
            ):
                continue

            zone = (
                self.zone_engine.get_zone(
                    event["x"],
                    event["y"]
                )
            )

            if not zone:
                continue

            track_id = (
                event["trackId"]
            )

            timestamp = (
                event["timestamp"]
            )

            key = (
                track_id,
                zone
            )

            if key not in track_zone_times:

                track_zone_times[key] = {
                    "start": timestamp,
                    "end": timestamp
                }

            else:

                track_zone_times[key][
                    "end"
                ] = timestamp

        for (
            track_zone,
            data
        ) in track_zone_times.items():

            track_id, zone = track_zone

            dwell = (
                data["end"]
                - data["start"]
            )

            if zone not in zone_data:

                zone_data[zone] = {
                    "visitors": 0,
                    "totalDwell": 0
                }

            zone_data[zone][
                "visitors"
            ] += 1

            zone_data[zone][
                "totalDwell"
            ] += dwell

        result = {}

        for (
            zone,
            data
        ) in zone_data.items():

            avg_dwell = (
                data["totalDwell"]
                / data["visitors"]
            )

            result[zone] = {

                "visitors":
                data["visitors"],

                "avgDwellTime":
                round(
                    avg_dwell,
                    2
                )
            }

        return result


if __name__ == "__main__":

    engine = (
        ZoneDwellEngine()
    )

    print(
        engine.calculate_dwell()
    )