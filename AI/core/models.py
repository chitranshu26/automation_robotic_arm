"""
==========================================================
RobotArmAI - Core Data Models
----------------------------------------------------------
This module contains the shared data structures used
throughout the entire RobotArmAI project.

Every module (Vision, Camera, Planner, Robot,
Communication, etc.) exchanges these objects.

Author : Chitranshu
==========================================================
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
import time


# ==========================================================
# Frame
# ==========================================================

@dataclass
class Frame:
    """
    One frame captured from the webcam.
    """

    image: object
    width: int
    height: int

    timestamp: float = field(default_factory=time.time)

    frame_id: int = 0


# ==========================================================
# Bounding Box
# ==========================================================

@dataclass
class BoundingBox:
    """
    Bounding box around a detected object.
    """

    x1: int
    y1: int

    x2: int
    y2: int

    @property
    def width(self):
        return self.x2 - self.x1

    @property
    def height(self):
        return self.y2 - self.y1

    @property
    def center(self):
        return (
            (self.x1 + self.x2) / 2,
            (self.y1 + self.y2) / 2
        )


# ==========================================================
# Detection
# ==========================================================

@dataclass
class Detection:
    """
    One object detected by YOLO.
    """

    class_name: str

    confidence: float

    bbox: BoundingBox

    center_x: float

    center_y: float

    depth: Optional[float] = None

    tracking_id: Optional[int] = None


# ==========================================================
# Camera Information
# ==========================================================

@dataclass
class CameraInfo:
    """
    Stores camera parameters.
    """

    width: int

    height: int

    fps: int

    camera_index: int

    camera_name: str = "Unknown"


# ==========================================================
# Target
# ==========================================================

@dataclass
class Target:
    """
    Represents the object selected for picking.
    """

    object_name: str

    x: float

    y: float

    z: float

    orientation: float

    confidence: float = 1.0


# ==========================================================
# Servo Angles
# ==========================================================

@dataclass
class ServoAngles:
    """
    Final servo angles sent to ESP32.
    """

    base: float

    shoulder: float

    elbow: float

    wrist_pitch: float

    wrist_roll: float

    gripper: float


# ==========================================================
# Motion Command
# ==========================================================

@dataclass
class MotionCommand:
    """
    Complete robot movement instruction.
    """

    target: Target

    servo_angles: ServoAngles

    speed: float

    acceleration: float


# ==========================================================
# Robot State
# ==========================================================

class RobotState(Enum):

    BOOT = "BOOT"

    INITIALIZING = "INITIALIZING"

    READY = "READY"

    SEARCHING = "SEARCHING"

    TARGET_FOUND = "TARGET_FOUND"

    PLANNING = "PLANNING"

    MOVING = "MOVING"

    GRABBING = "GRABBING"

    LIFTING = "LIFTING"

    PLACING = "PLACING"

    RETURNING_HOME = "RETURNING_HOME"

    STOPPED = "STOPPED"

    ERROR = "ERROR"