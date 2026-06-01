# tests/extract_frames.py

import cv2

video_path = r"data\CAM 5.mp4"

cap = cv2.VideoCapture(video_path)

frames_to_save = [100, 500, 1000, 1500]

current = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    if current in frames_to_save:
        cv2.imwrite(
            f"outputs/zones/frame_{current}.jpg",
            frame
        )

    current += 1

cap.release()

print("Done")