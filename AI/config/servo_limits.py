"""
==========================================================
RobotArmAI - Servo Configuration
----------------------------------------------------------
Defines servo limits, home positions and motion settings.

Author : Chitranshu
==========================================================
"""

from dataclasses import dataclass


# ==========================================================
# Servo Configuration
# ==========================================================

@dataclass(frozen=True)
class ServoConfig:
    """
    Configuration for one servo.
    """

    name: str

    pin: int

    minimum: int

    maximum: int

    home: int

    speed: int


# ==========================================================
# Servo Definitions
# ==========================================================

GRIPPER = ServoConfig(
    name="Gripper",
    pin=13,
    minimum=0,
    maximum=82,
    home=0,
    speed=30
)

WRIST_ROLL = ServoConfig(
    name="Wrist Roll",
    pin=12,
    minimum=0,
    maximum=180,
    home=97,
    speed=30
)

WRIST_PITCH = ServoConfig(
    name="Wrist Pitch",
    pin=14,
    minimum=0,
    maximum=180,
    home=102,
    speed=30
)

ELBOW = ServoConfig(
    name="Elbow",
    pin=27,
    minimum=0,
    maximum=110,
    home=55,
    speed=30
)

SHOULDER = ServoConfig(
    name="Shoulder",
    pin=26,
    minimum=135,
    maximum=180,
    home=180,
    speed=30
)

BASE = ServoConfig(
    name="Base",
    pin=25,
    minimum=0,
    maximum=180,
    home=90,
    speed=30
)


# ==========================================================
# Servo List
# ==========================================================

SERVOS = [

    GRIPPER,

    WRIST_ROLL,

    WRIST_PITCH,

    ELBOW,

    SHOULDER,

    BASE

]


# ==========================================================
# Servo Count
# ==========================================================

SERVO_COUNT = len(SERVOS)