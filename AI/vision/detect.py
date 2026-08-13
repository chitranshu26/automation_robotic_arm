"""
==============================================================
RobotArmAI - Object Detection Module
==============================================================

Uses YOLOv8 for real-time object detection.

Responsibilities:
    - Load YOLO model
    - Detect objects
    - Convert YOLO output to RobotArmAI format
    - Draw detections
    - Return structured detection data

Author : Chitranshu
==============================================================
"""

import cv2
from ultralytics import YOLO

from AI.config.settings import MODEL_PATH
from AI.core.logger import vision_logger
from AI.core.exceptions import VisionError


class Detector:

    def __init__(self):

        self.model = None
        self.class_names = {}

        self.load_model()

    # ---------------------------------------------------------

    def load_model(self):

        try:

            vision_logger.info("Loading YOLO model...")

            self.model = YOLO(MODEL_PATH)

            self.class_names = self.model.names

            vision_logger.info("YOLO model loaded successfully.")

        except Exception as e:

            raise VisionError(f"Unable to load model : {e}")

    # ---------------------------------------------------------

    def detect(self, frame):

        detections = []

        try:

            results = self.model(frame, verbose=False)

            result = results[0]

            for box in result.boxes:

                x1, y1, x2, y2 = box.xyxy[0].tolist()

                confidence = float(box.conf[0])

                class_id = int(box.cls[0])

                class_name = self.class_names[class_id]

                width = int(x2 - x1)
                height = int(y2 - y1)

                center_x = int((x1 + x2) / 2)
                center_y = int((y1 + y2) / 2)

                detections.append({

                    "class_id": class_id,

                    "class_name": class_name,

                    "confidence": round(confidence, 3),

                    "bbox": {
                        "x1": int(x1),
                        "y1": int(y1),
                        "x2": int(x2),
                        "y2": int(y2)
                    },

                    "center": {
                        "x": center_x,
                        "y": center_y
                    },

                    "width": width,
                    "height": height,
                    "area": width * height

                })

            vision_logger.info(f"{len(detections)} object(s) detected.")

            return detections

        except Exception as e:

            raise VisionError(f"Detection failed : {e}")

    # ---------------------------------------------------------

    def draw_detections(self, frame, detections):

        for obj in detections:

            box = obj["bbox"]

            x1 = box["x1"]
            y1 = box["y1"]
            x2 = box["x2"]
            y2 = box["y2"]

            label = f'{obj["class_name"]} {obj["confidence"]:.2f}'

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.circle(
                frame,
                (
                    obj["center"]["x"],
                    obj["center"]["y"]
                ),
                4,
                (0, 0, 255),
                -1
            )

            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        return frame

    # ---------------------------------------------------------

    def get_best_detection(self, detections):

        if len(detections) == 0:
            return None

        return max(
            detections,
            key=lambda x: x["confidence"]
        )

    # ---------------------------------------------------------

    def get_objects(self, frame):

        detections = self.detect(frame)

        annotated = self.draw_detections(
            frame.copy(),
            detections
        )

        return annotated, detections


# ==============================================================
# Standalone Test
# ==============================================================

if __name__ == "__main__":

    from AI.camera.camera import Camera

    camera = Camera()

    detector = Detector()

    camera.open()

    while True:

        frame = camera.read()

        output, detections = detector.get_objects(frame)

        cv2.imshow("RobotArmAI Detection", output)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()

    cv2.destroyAllWindows()