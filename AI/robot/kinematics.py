"""
==============================================================
RobotArmAI - Robot Kinematics
--------------------------------------------------------------
Provides Forward and Inverse Kinematics.

Author : Chitranshu
==============================================================
"""

import math

from AI.core.logger import robot_logger


class Kinematics:

    def __init__(self):

        # ----------------------------------------------------
        # Temporary robot dimensions (cm)
        # Replace after measuring the robot.
        # ----------------------------------------------------

        self.base_height = 10

        self.link1 = 15

        self.link2 = 15

        self.link3 = 8

        robot_logger.info("Kinematics initialized.")

    # ======================================================

    def forward(self,
                base,
                shoulder,
                elbow):

        """
        Forward Kinematics

        Servo Angles
              ↓
        End Effector Position
        """

        t1 = math.radians(base)

        t2 = math.radians(shoulder)

        t3 = math.radians(elbow)

        r = (

            self.link1 * math.cos(t2)

            +

            self.link2 * math.cos(t2 + t3)

        )

        x = r * math.cos(t1)

        y = r * math.sin(t1)

        z = (

            self.base_height

            +

            self.link1 * math.sin(t2)

            +

            self.link2 * math.sin(t2 + t3)

        )

        return {

            "x": x,

            "y": y,

            "z": z

        }

    # ======================================================

    def inverse(self,
                x,
                y,
                z):

        """
        Inverse Kinematics

        XYZ
          ↓
        Servo Angles
        """

        base = math.degrees(

            math.atan2(y, x)

        )

        r = math.sqrt(

            x ** 2 +

            y ** 2

        )

        z = z - self.base_height

        d = math.sqrt(

            r ** 2 +

            z ** 2

        )

        cos_elbow = (

            d ** 2

            -

            self.link1 ** 2

            -

            self.link2 ** 2

        ) / (

            2 *

            self.link1 *

            self.link2

        )

        cos_elbow = max(

            -1,

            min(

                1,

                cos_elbow

            )

        )

        elbow = math.acos(

            cos_elbow

        )

        shoulder = (

            math.atan2(

                z,

                r

            )

            -

            math.atan2(

                self.link2 * math.sin(elbow),

                self.link1 + self.link2 * math.cos(elbow)

            )

        )

        return {

            "base": round(base,2),

            "shoulder": round(

                math.degrees(shoulder),

                2

            ),

            "elbow": round(

                math.degrees(elbow),

                2

            )

        }

    # ======================================================

    def reachable(
            self,
            x,
            y,
            z):

        """
        Check if point is reachable.
        """

        distance = math.sqrt(

            x*x +

            y*y +

            (z-self.base_height)**2

        )

        maximum = self.link1 + self.link2

        return distance <= maximum


# ==========================================================
# Standalone Test
# ==========================================================

if __name__ == "__main__":

    robot = Kinematics()

    point = robot.forward(

        90,

        60,

        40

    )

    print(point)

    angles = robot.inverse(

        point["x"],

        point["y"],

        point["z"]

    )

    print(angles)