"""
==============================================================
RobotArmAI - ESP32 Communication Client
--------------------------------------------------------------
Handles communication between the AI software and ESP32.

Author : Chitranshu
==============================================================
"""

import requests

from AI.config.settings import ESP32_IP
from AI.core.logger import robot_logger
from AI.core.exceptions import ESP32ConnectionError


class ESP32Client:

    def __init__(self):

        self.base_url = f"http://{ESP32_IP}"

        robot_logger.info(
            f"ESP32 Client initialized ({self.base_url})"
        )

    # ======================================================

    def send_angles(
        self,
        claw,
        m0,
        m1,
        m2,
        m3,
        m4
    ):

        url = (

            f"{self.base_url}/move?"

            f"claw={claw}"

            f"&m0={m0}"

            f"&m1={m1}"

            f"&m2={m2}"

            f"&m3={m3}"

            f"&m4={m4}"

        )

        try:

            response = requests.get(
                url,
                timeout=3
            )

            response.raise_for_status()

            robot_logger.info(
                f"Servo Command Sent : "
                f"{claw}, {m0}, {m1}, {m2}, {m3}, {m4}"
            )

            return True

        except Exception as e:

            robot_logger.error(str(e))

            raise ESP32ConnectionError(e)

    # ======================================================

    def home(self):

        try:

            response = requests.get(

                f"{self.base_url}/home",

                timeout=3

            )

            response.raise_for_status()

            robot_logger.info("Robot returned HOME")

            return True

        except Exception as e:

            raise ESP32ConnectionError(e)

    # ======================================================

    def stop(self):

        try:

            response = requests.get(

                f"{self.base_url}/stop",

                timeout=3

            )

            response.raise_for_status()

            robot_logger.info("Emergency Stop")

            return True

        except Exception as e:

            raise ESP32ConnectionError(e)

    # ======================================================

    def ping(self):

        try:

            requests.get(

                self.base_url,

                timeout=2

            )

            return True

        except:

            return False


# ==========================================================
# Standalone Test
# ==========================================================

if __name__ == "__main__":

    esp = ESP32Client()

    print("Ping :", esp.ping())

    esp.home()