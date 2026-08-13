"""
==============================================================
RobotArmAI - Target Selection Module
--------------------------------------------------------------
Chooses the best object for the robot to pick.

Author : Chitranshu
==============================================================
"""

from AI.core.logger import vision_logger


class TargetSelector:

    def __init__(self):

        self.allowed_classes = None

        vision_logger.info("Target Selector Initialized")

    # ----------------------------------------------------------

    def set_allowed_classes(self, classes):

        """
        Example:

        ["bottle","cup"]
        """

        self.allowed_classes = classes

    # ----------------------------------------------------------

    def select(self, detections):

        """
        Returns the best target.

        Priority:
        1. Allowed class
        2. Highest confidence
        """

        if len(detections) == 0:
            return None

        candidates = detections

        if self.allowed_classes:

            candidates = [

                obj

                for obj in detections

                if obj["class_name"] in self.allowed_classes

            ]

            if len(candidates) == 0:
                return None

        best = max(

            candidates,

            key=lambda obj: obj["confidence"]

        )

        vision_logger.info(

            f"Selected Target : "

            f'{best["class_name"]} '

            f'({best["confidence"]:.2f})'

        )

        return best

    # ----------------------------------------------------------

    def select_largest(self, detections):

        """
        Returns largest object.
        """

        if len(detections) == 0:
            return None

        return max(

            detections,

            key=lambda obj: obj["area"]

        )

    # ----------------------------------------------------------

    def select_closest_to_center(

        self,

        detections,

        frame_width,

        frame_height

    ):

        """
        Returns object closest to image center.
        """

        if len(detections) == 0:
            return None

        cx = frame_width / 2

        cy = frame_height / 2

        def distance(obj):

            x = obj["center"]["x"]

            y = obj["center"]["y"]

            return (x-cx)**2 + (y-cy)**2

        return min(

            detections,

            key=distance

        )


# ==============================================================
# Standalone Test
# ==============================================================

if __name__ == "__main__":

    selector = TargetSelector()

    detections = [

        {

            "class_name":"bottle",

            "confidence":0.91,

            "area":12000,

            "center":{"x":400,"y":250}

        },

        {

            "class_name":"cup",

            "confidence":0.82,

            "area":15000,

            "center":{"x":200,"y":180}

        }

    ]

    selector.set_allowed_classes(

        ["bottle"]

    )

    target = selector.select(

        detections

    )

    print(target)