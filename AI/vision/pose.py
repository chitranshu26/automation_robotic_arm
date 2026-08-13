"""
==============================================================
RobotArmAI - Object Pose Estimation
--------------------------------------------------------------
Estimates object orientation and grasp pose.

Author : Chitranshu
==============================================================
"""

import cv2
import numpy as np

from AI.core.logger import vision_logger


class PoseEstimator:

    def __init__(self):
        vision_logger.info("Pose Estimator initialized.")

    # ---------------------------------------------------------

    def estimate(self, frame, detection):
        """
        Estimate pose of one detected object.

        Parameters
        ----------
        frame : ndarray
            Original image.

        detection : dict
            Detection returned by detect.py

        Returns
        -------
        dict
        """

        box = detection["bbox"]

        x1 = box["x1"]
        y1 = box["y1"]
        x2 = box["x2"]
        y2 = box["y2"]

        roi = frame[y1:y2, x1:x2]

        if roi.size == 0:
            return None

        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

        _, thresh = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        if len(contours) == 0:
            return None

        contour = max(contours, key=cv2.contourArea)

        rect = cv2.minAreaRect(contour)

        (cx, cy), (w, h), angle = rect

        cx += x1
        cy += y1

        return {

            "center": (
                int(cx),
                int(cy)
            ),

            "width": float(w),

            "height": float(h),

            "angle": float(angle),

            "aspect_ratio": float(w / h) if h != 0 else 0.0

        }

    # ---------------------------------------------------------

    def draw_pose(self, frame, pose):

        if pose is None:
            return frame

        cx, cy = pose["center"]

        angle = pose["angle"]

        length = 60

        x2 = int(
            cx + length * np.cos(np.radians(angle))
        )

        y2 = int(
            cy + length * np.sin(np.radians(angle))
        )

        cv2.circle(
            frame,
            (cx, cy),
            5,
            (0, 0, 255),
            -1
        )

        cv2.line(
            frame,
            (cx, cy),
            (x2, y2),
            (255, 0, 0),
            2
        )

        cv2.putText(
            frame,
            f"{angle:.1f} deg",
            (cx + 10, cy - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 0),
            2
        )

        return frame