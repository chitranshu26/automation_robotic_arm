"""
==============================================================
RobotArmAI - Camera Calibration
--------------------------------------------------------------
Converts image pixels into robot world coordinates.

Author : Chitranshu
==============================================================
"""

import cv2
import numpy as np

from AI.core.logger import camera_logger


class CameraCalibration:

    def __init__(self):

        # ------------------------------------------------------
        # These values will be replaced after calibration.
        # ------------------------------------------------------

        self.pixel_to_cm = 0.10

        self.origin_x = 0

        self.origin_y = 0

        self.frame_width = 640

        self.frame_height = 480

        camera_logger.info("Camera Calibration Initialized")

    # ==========================================================

    def set_frame_size(self, width, height):

        self.frame_width = width
        self.frame_height = height

    # ==========================================================

    def set_scale(self, pixel_to_cm):

        self.pixel_to_cm = pixel_to_cm

    # ==========================================================

    def set_origin(self, x, y):

        self.origin_x = x
        self.origin_y = y

    # ==========================================================

    def pixel_to_world(self, pixel_x, pixel_y):

        """
        Convert image pixels into robot coordinates.
        """

        world_x = (

            pixel_x - self.origin_x

        ) * self.pixel_to_cm

        world_y = (

            pixel_y - self.origin_y

        ) * self.pixel_to_cm

        return {

            "x": round(world_x, 2),

            "y": round(world_y, 2)

        }

    # ==========================================================

    def world_to_pixel(self, world_x, world_y):

        pixel_x = int(

            world_x / self.pixel_to_cm

            + self.origin_x

        )

        pixel_y = int(

            world_y / self.pixel_to_cm

            + self.origin_y

        )

        return pixel_x, pixel_y

    # ==========================================================

    def draw_origin(self, frame):

        cv2.circle(

            frame,

            (self.origin_x, self.origin_y),

            8,

            (0,0,255),

            -1

        )

        cv2.putText(

            frame,

            "Origin",

            (self.origin_x+10,self.origin_y),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.6,

            (0,0,255),

            2

        )

        return frame

    # ==========================================================

    def draw_grid(self, frame, spacing=50):

        for x in range(

            0,

            self.frame_width,

            spacing

        ):

            cv2.line(

                frame,

                (x,0),

                (x,self.frame_height),

                (60,60,60),

                1

            )

        for y in range(

            0,

            self.frame_height,

            spacing

        ):

            cv2.line(

                frame,

                (0,y),

                (self.frame_width,y),

                (60,60,60),

                1

            )

        return frame


# ==============================================================
# Standalone Test
# ==============================================================

if __name__ == "__main__":

    calibration = CameraCalibration()

    calibration.set_origin(320,240)

    calibration.set_scale(0.10)

    print(

        calibration.pixel_to_world(

            400,

            300

        )

    )