"""
==============================================================
RobotArmAI - Object Segmentation Module
--------------------------------------------------------------
Performs object segmentation using YOLO segmentation models.

Author : Chitranshu
==============================================================
"""

import cv2
import numpy as np
from ultralytics import YOLO

from AI.config.settings import YOLO_MODEL
from AI.core.logger import vision_logger


class Segmenter:

    def __init__(self, model_path=None):

        if model_path is None:
            model_path = str(YOLO_MODEL)

        self.model = YOLO(model_path)

        vision_logger.info("Segmentation model loaded.")

    # ---------------------------------------------------------

    def segment(self, frame):

        results = self.model(frame, verbose=False)

        result = results[0]

        objects = []

        if result.masks is None:
            return objects

        masks = result.masks.data.cpu().numpy()

        boxes = result.boxes

        for i in range(len(boxes)):

            box = boxes[i]

            class_id = int(box.cls[0])

            confidence = float(box.conf[0])

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            mask = masks[i]

            mask = cv2.resize(
                mask,
                (frame.shape[1], frame.shape[0])
            )

            mask = (mask > 0.5).astype(np.uint8)

            objects.append({

                "class_id": class_id,

                "class_name": self.model.names[class_id],

                "confidence": confidence,

                "bbox": {
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2
                },

                "mask": mask

            })

        return objects

    # ---------------------------------------------------------

    def draw_masks(self, frame, objects):

        output = frame.copy()

        for obj in objects:

            mask = obj["mask"]

            color = np.random.randint(
                0,
                255,
                size=3,
                dtype=np.uint8
            )

            colored = np.zeros_like(output)

            colored[:] = color

            output = np.where(
                mask[..., None],
                cv2.addWeighted(
                    output,
                    0.6,
                    colored,
                    0.4,
                    0
                ),
                output
            )

            box = obj["bbox"]

            cv2.rectangle(

                output,

                (box["x1"], box["y1"]),

                (box["x2"], box["y2"]),

                (0,255,0),

                2

            )

            cv2.putText(

                output,

                f'{obj["class_name"]} {obj["confidence"]:.2f}',

                (box["x1"], box["y1"]-8),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.6,

                (255,255,255),

                2

            )

        return output


# ==============================================================
# Standalone Test
# ==============================================================

if __name__ == "__main__":

    from AI.camera.camera import Camera

    camera = Camera()

    camera.open()

    segmenter = Segmenter()

    while True:

        frame = camera.read()

        objects = segmenter.segment(frame)

        output = segmenter.draw_masks(frame, objects)

        cv2.imshow(
            "RobotArmAI Segmentation",
            output
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()

    cv2.destroyAllWindows()