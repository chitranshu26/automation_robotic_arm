"""
==========================================================
RobotArmAI - Camera Manager
----------------------------------------------------------
Handles webcam initialization, frame capture and release.

Author : Chitranshu
==========================================================
"""

import cv2

from AI.config.settings import (
    CAMERA_INDEX,
    FRAME_WIDTH,
    FRAME_HEIGHT,
    FPS
)

from AI.core.logger import camera_logger
from AI.core.exceptions import (
    CameraNotFoundError,
    CameraReadError
)


class Camera:

    def __init__(self):

        self.capture = None

        self.width = FRAME_WIDTH

        self.height = FRAME_HEIGHT

        self.fps = FPS

    # ======================================================

    def open(self):

        self.capture = cv2.VideoCapture(CAMERA_INDEX)

        if not self.capture.isOpened():

            raise CameraNotFoundError(
                "Unable to open webcam."
            )

        self.capture.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            self.width
        )

        self.capture.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            self.height
        )

        self.capture.set(
            cv2.CAP_PROP_FPS,
            self.fps
        )

        camera_logger.info("Camera initialized.")

    # ======================================================

    def read(self):

        if self.capture is None:

            raise CameraNotFoundError(
                "Camera has not been opened."
            )

        success, frame = self.capture.read()

        if not success:

            raise CameraReadError(
                "Unable to capture frame."
            )

        return frame

    # ======================================================

    def release(self):

        if self.capture is not None:

            self.capture.release()

            camera_logger.info("Camera released.")

    # ======================================================

    def is_open(self):

        if self.capture is None:

            return False

        return self.capture.isOpened()

if __name__ == "__main__":
    print("Camera module loaded successfully.")