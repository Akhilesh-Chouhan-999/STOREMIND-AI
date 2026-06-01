import json
from pathlib import Path


class SessionEngine:

    def __init__(
        self,
        raw_events_file=None,
        output_file=None
    ):

        root = Path(__file__).resolve().parent.parent
        self.raw_events_file = Path(raw_events_file) if raw_events_file is not None else root / "outputs/events/events.json"
        self.output_file = Path(output_file) if output_file is not None else root / "outputs/events/session_events.json"


    def build_sessions(self):

        if not Path(
            self.raw_events_file
        ).exists():

            print(
                "Raw events file not found."
            )

            return

        with open(
            self.raw_events_file,
            "r"
        ) as f:

            events = json.load(f)

        sessions = {}

        for event in events:

            track_id = str(
                event["trackId"]
            )

            timestamp = float(
                event["timestamp"]
            )

            if track_id not in sessions:

                sessions[
                    track_id
                ] = {

                    "trackId": int(
                        track_id
                    ),

                    "firstSeen": timestamp,

                    "lastSeen": timestamp
                }

            sessions[
                track_id
            ]["lastSeen"] = timestamp

        final_sessions = []

        for track_id, session in sessions.items():

            duration = round(
                session["lastSeen"]
                - session["firstSeen"],
                2
            )

            final_sessions.append({

                "eventType": "SESSION",

                "trackId": session[
                    "trackId"
                ],

                "firstSeen": session[
                    "firstSeen"
                ],

                "lastSeen": session[
                    "lastSeen"
                ],

                "duration": duration
            })

        with open(
            self.output_file,
            "w"
        ) as f:

            json.dump(
                final_sessions,
                f,
                indent=4
            )

        print(
            f"Generated {len(final_sessions)} sessions"
        )


if __name__ == "__main__":

    engine = SessionEngine()

    engine.build_sessions()