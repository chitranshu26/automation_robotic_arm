"""
==============================================================
RobotArmAI - Trajectory Generator
--------------------------------------------------------------
Generates smooth servo trajectories.

Author : Chitranshu
==============================================================
"""

import time

from AI.core.logger import robot_logger


class TrajectoryPlanner:

    def __init__(self, step=2, delay=0.02):

        self.step = step
        self.delay = delay

        robot_logger.info("Trajectory Planner Initialized")

    # =====================================================

    def interpolate(self, start, end):

        """
        Generate intermediate servo values.
        """

        if start == end:
            return [start]

        trajectory = []

        if start < end:

            angle = start

            while angle < end:

                trajectory.append(angle)

                angle += self.step

            trajectory.append(end)

        else:

            angle = start

            while angle > end:

                trajectory.append(angle)

                angle -= self.step

            trajectory.append(end)

        return trajectory

    # =====================================================

    def synchronize(self, current, target):

        """
        Generate synchronized trajectory for all servos.
        """

        names = current.keys()

        servo_paths = {}

        maximum = 0

        for name in names:

            path = self.interpolate(

                current[name],

                target[name]

            )

            servo_paths[name] = path

            maximum = max(

                maximum,

                len(path)

            )

        synchronized = []

        for i in range(maximum):

            point = {}

            for name in names:

                path = servo_paths[name]

                if i < len(path):

                    point[name] = path[i]

                else:

                    point[name] = path[-1]

            synchronized.append(point)

        return synchronized

    # =====================================================

    def execute(self,

                esp32,

                current,

                target):

        """
        Execute trajectory.
        """

        trajectory = self.synchronize(

            current,

            target

        )

        robot_logger.info(

            f"Executing trajectory "

            f"({len(trajectory)} steps)"

        )

        for point in trajectory:

            esp32.send_angles(

                point["claw"],

                point["m0"],

                point["m1"],

                point["m2"],

                point["m3"],

                point["m4"]

            )

            time.sleep(

                self.delay

            )

        return target


# ==========================================================
# Standalone Test
# ==========================================================

if __name__ == "__main__":

    planner = TrajectoryPlanner()

    current = {

        "claw":0,

        "m0":90,

        "m1":90,

        "m2":90,

        "m3":180,

        "m4":90

    }

    target = {

        "claw":45,

        "m0":120,

        "m1":110,

        "m2":70,

        "m3":150,

        "m4":45

    }

    trajectory = planner.synchronize(

        current,

        target

    )

    print(

        f"Generated {len(trajectory)} trajectory points"

    )

    for point in trajectory:

        print(point)