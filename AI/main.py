"""
==============================================================
RobotArmAI
--------------------------------------------------------------
Main Application

Author : Chitranshu
==============================================================
"""

import cv2

from AI.camera.camera import Camera
from AI.vision.detect import Detector
from AI.vision.tracker import ObjectTracker
from AI.vision.pose import PoseEstimator

from AI.core.logger import robot_logger


def main():

    robot_logger.info("=" * 60)
    robot_logger.info("RobotArmAI Started")
    robot_logger.info("=" * 60)

    # -----------------------------------------------------
    # Initialize Modules
    # -----------------------------------------------------

    camera = Camera()

    detector = Detector()

    tracker = ObjectTracker()

    pose = PoseEstimator()

    camera.open()

    robot_logger.info("Camera Started")

    # -----------------------------------------------------
    # Main Loop
    # -----------------------------------------------------

    while True:

        frame = camera.read()

        if frame is None:
            continue

        # ---------------------------------------------

        detections = detector.detect(frame)

        detections = tracker.update(detections)

        output = detector.draw_detections(
            frame.copy(),
            detections
        )

        # ---------------------------------------------

        for obj in detections:

            estimated_pose = pose.estimate(
                frame,
                obj
            )

            output = pose.draw_pose(
                output,
                estimated_pose
            )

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

        # ---------------------------------------------

        cv2.imshow(

            "RobotArmAI",

            output

        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

    # -----------------------------------------------------

    camera.release()

    cv2.destroyAllWindows()

    robot_logger.info("RobotArmAI Closed")


if __name__ == "__main__":

    main()