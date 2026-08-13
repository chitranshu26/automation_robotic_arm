"""
==============================================================
RobotArmAI - Object Tracker
--------------------------------------------------------------
Tracks detected objects across frames and assigns IDs.

Author : Chitranshu
==============================================================
"""

import math

from AI.core.logger import vision_logger


class ObjectTracker:

    def __init__(self, max_distance=50):

        self.max_distance = max_distance

        self.next_id = 0

        self.tracks = {}

        vision_logger.info("Object Tracker initialized.")

    # ---------------------------------------------------------

    def _distance(self, p1, p2):

        return math.sqrt(

            (p1[0] - p2[0]) ** 2 +

            (p1[1] - p2[1]) ** 2

        )

    # ---------------------------------------------------------

    def update(self, detections):

        updated_tracks = {}

        assigned = set()

        for detection in detections:

            center = (

                detection["center"]["x"],

                detection["center"]["y"]

            )

            best_id = None

            best_distance = self.max_distance

            for object_id, previous in self.tracks.items():

                if object_id in assigned:
                    continue

                previous_center = previous["center"]

                distance = self._distance(
                    center,
                    previous_center
                )

                if distance < best_distance:

                    best_distance = distance

                    best_id = object_id

            if best_id is None:

                best_id = self.next_id

                self.next_id += 1

            assigned.add(best_id)

            detection["id"] = best_id

            updated_tracks[best_id] = {

                "center": center,

                "detection": detection

            }

        self.tracks = updated_tracks

        vision_logger.info(

            f"Tracking {len(updated_tracks)} object(s)."

        )

        return [

            track["detection"]

            for track in self.tracks.values()

        ]

    # ---------------------------------------------------------

    def reset(self):

        self.tracks.clear()

        self.next_id = 0

        vision_logger.info("Tracker reset.")

    # ---------------------------------------------------------

    def get_tracks(self):

        return self.tracks


# ==============================================================
# Standalone Test
# ==============================================================

if __name__ == "__main__":

    import cv2

    from AI.camera.camera import Camera

    from AI.vision.detect import Detector

    camera = Camera()

    detector = Detector()

    tracker = ObjectTracker()

    camera.open()

    while True:

        frame = camera.read()

        detections = detector.detect(frame)

        detections = tracker.update(detections)

        output = detector.draw_detections(frame, detections)

        for obj in detections:

            x = obj["bbox"]["x1"]

            y = obj["bbox"]["y1"] - 30

            cv2.putText(

                output,

                f'ID {obj["id"]}',

                (x, y),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.7,

                (0, 255, 255),

                2

            )

        cv2.imshow(

            "RobotArmAI Tracker",

            output

        )

        if cv2.waitKey(1) & 0xFF == ord("q"):

            break

    camera.release()

    cv2.destroyAllWindows()