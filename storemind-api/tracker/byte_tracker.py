import cv2
import supervision as sv
import torch
import os

from ultralytics import YOLO
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.append(
    str(ROOT_DIR)
)

from events.event_generator import (
    EventGenerator
)

# Cross-platform video path
VIDEO_PATH = str(ROOT_DIR / "data" / "CAM 3.mp4")
CAMERA_ID = "CAM_3"

model = YOLO(str(ROOT_DIR / "yolov8n.pt"))

tracker = sv.ByteTrack()

event_generator = EventGenerator()

cap = cv2.VideoCapture(
    VIDEO_PATH
)

fps = cap.get(
    cv2.CAP_PROP_FPS
)
if not fps or fps == 0:
    fps = 30.0  # Fallback

frame_number = 0

print(
    "Video Opened:",
    cap.isOpened()
)

# Configure device based on CUDA availability
device = 0 if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# Read limits and headless config from environment
headless = os.environ.get("HEADLESS", "false").lower() == "true"
max_frames = int(os.environ.get("MAX_FRAMES", "0"))

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_number += 1
    
    if max_frames > 0 and frame_number > max_frames:
        print(f"Reached MAX_FRAMES limit of {max_frames}. Stopping.")
        break

    results = model(
        frame,
        classes=[0],
        verbose=False,
        device=device
    )[0]

    detections = sv.Detections.from_ultralytics(
        results
    )

    detections = tracker.update_with_detections(
        detections
    )

    tracker_ids = (
        detections.tracker_id
        if detections.tracker_id is not None
        else []
    )

    for i, tracker_id in enumerate(
        tracker_ids
    ):

        timestamp = (
            frame_number / fps
        )

        x1, y1, x2, y2 = (
            detections.xyxy[i]
        )

        center_x = int(
            (x1 + x2) / 2
        )

        center_y = int(
            (y1 + y2) / 2
        )

        event = (
            event_generator
            .create_detection_event(
                track_id=int(
                    tracker_id
                ),
                camera_id=CAMERA_ID,
                frame_number=frame_number,
                timestamp=timestamp,
                x=center_x,
                y=center_y
            )
        )

        event_generator.save_event(
            event
        )

    if not headless:
        try:
            cv2.imshow(
                "ByteTrack",
                frame
            )

            if (
                cv2.waitKey(1)
                & 0xFF
                == 27
            ):
                break
        except Exception as e:
            print(f"Error displaying frame (switching to headless mode): {e}")
            headless = True

cap.release()
if not headless:
    try:
        cv2.destroyAllWindows()
    except:
        pass

print(
    "Event generation completed."
)