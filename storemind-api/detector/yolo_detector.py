from ultralytics import YOLO
import cv2


class YOLODetector:

    def __init__(self, model_path="yolov8n.pt"):
        self.model = YOLO(model_path)

    def detect(self, frame):

        results = self.model(
            frame,
            classes=[0],
            verbose=False,
            device=0
        )

        detections = []

        for result in results:

            boxes = result.boxes

            for box in boxes:

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                confidence = float(
                    box.conf[0]
                )

                detections.append({
                    "bbox": [x1, y1, x2, y2],
                    "confidence": confidence
                })

        return detections


if __name__ == "__main__":

    detector = YOLODetector()

    video_path = r"data\CAM 3.mp4"

    cap = cv2.VideoCapture(video_path)

    print("Video Opened:", cap.isOpened())

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        detections = detector.detect(frame)

        for det in detections:

            x1, y1, x2, y2 = det["bbox"]

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

        cv2.imshow(
            "YOLO Detection",
            frame
        )

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()

    cv2.destroyAllWindows()