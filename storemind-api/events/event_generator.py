import json
from pathlib import Path
import atexit


class EventGenerator:

    def __init__(
        self,
        output_file="outputs/events/events.json"
    ):

        self.output_file = output_file
        self.events = []

        Path(
            self.output_file
        ).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Load existing events once
        if Path(self.output_file).exists():
            try:
                with open(self.output_file, "r") as f:
                    self.events = json.load(f)
            except Exception as e:
                print(f"Warning: Failed to load existing events: {e}")
                self.events = []
        
        # Register automatic flush at exit
        atexit.register(self.flush)

    def create_detection_event(
        self,
        track_id,
        camera_id,
        frame_number,
        timestamp,
        x,
        y
    ):

        return {

            "eventType": "DETECTION",

            "trackId": int(track_id),

            "cameraId": camera_id,

            "frameNumber": int(frame_number),

            "timestamp": float(timestamp),

            "x": int(x),

            "y": int(y)
        }

    def save_event(
        self,
        event
    ):
        self.events.append(event)

    def flush(self):
        if not self.events:
            return
            
        try:
            with open(
                self.output_file,
                "w"
            ) as f:

                json.dump(
                    self.events,
                    f,
                    indent=4
                )
            print(f"Successfully flushed {len(self.events)} events to {self.output_file}")
        except Exception as e:
            print(f"Error saving events: {e}")