"""
==========================================================
RobotArmAI - Workspace Configuration
----------------------------------------------------------
Defines the robot workspace, table dimensions and
camera position.

Author : Chitranshu
==========================================================
"""

from dataclasses import dataclass


# ==========================================================
# Workspace
# ==========================================================

@dataclass(frozen=True)
class Workspace:

    width: float

    depth: float

    height: float

    origin_x: float

    origin_y: float

    origin_z: float


# ==========================================================
# Camera
# ==========================================================

@dataclass(frozen=True)
class CameraPosition:

    x: float

    y: float

    z: float

    pitch: float

    yaw: float

    roll: float


# ==========================================================
# Robot Link Lengths
# ==========================================================

@dataclass(frozen=True)
class RobotDimensions:

    base_height: float

    shoulder_length: float

    elbow_length: float

    wrist_length: float

    gripper_length: float


# ==========================================================
# Workspace (Temporary Values)
# Replace after measuring the real robot.
# ==========================================================

ROBOT_WORKSPACE = Workspace(

    width=60.0,
    depth=60.0,
    height=50.0,

    origin_x=0.0,
    origin_y=0.0,
    origin_z=0.0

)


# ==========================================================
# Camera Position
# Temporary values
# ==========================================================

CAMERA = CameraPosition(

    x=0.0,
    y=-45.0,
    z=50.0,

    pitch=-45.0,
    yaw=0.0,
    roll=0.0

)


# ==========================================================
# Robot Dimensions
# Temporary values
# ==========================================================

ROBOT = RobotDimensions(

    base_height=10.0,

    shoulder_length=15.0,

    elbow_length=15.0,

    wrist_length=10.0,

    gripper_length=8.0

)