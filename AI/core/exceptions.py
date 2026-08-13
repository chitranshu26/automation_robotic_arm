"""
==============================================================
RobotArmAI - Custom Exceptions
--------------------------------------------------------------
Defines all project-specific exceptions.

Author : Chitranshu
==============================================================
"""


# ==========================================================
# Base Exception
# ==========================================================

class RobotArmException(Exception):
    """
    Base exception for RobotArmAI.
    """
    pass


# ==========================================================
# Camera Exceptions
# ==========================================================

class CameraError(RobotArmException):
    """
    Base camera exception.
    """
    pass


class CameraNotFoundError(CameraError):
    """
    Camera could not be opened.
    """
    pass


class CameraReadError(CameraError):
    """
    Failed to read frame from camera.
    """
    pass


class CameraCalibrationError(CameraError):
    """
    Camera calibration failed.
    """
    pass


# ==========================================================
# Vision Exceptions
# ==========================================================

class VisionError(RobotArmException):
    """
    Base vision exception.
    """
    pass


class ModelLoadError(VisionError):
    """
    Failed to load AI model.
    """
    pass


class DetectionError(VisionError):
    """
    Object detection failed.
    """
    pass


class TrackingError(VisionError):
    """
    Object tracking failed.
    """
    pass


class SegmentationError(VisionError):
    """
    Image segmentation failed.
    """
    pass


class PoseEstimationError(VisionError):
    """
    Pose estimation failed.
    """
    pass


# ==========================================================
# Robot Exceptions
# ==========================================================

class RobotError(RobotArmException):
    """
    Base robot exception.
    """
    pass


class InverseKinematicsError(RobotError):
    """
    IK solver failed.
    """
    pass


class ForwardKinematicsError(RobotError):
    """
    FK solver failed.
    """
    pass


class MotionPlanningError(RobotError):
    """
    Motion planner failed.
    """
    pass


class TrajectoryError(RobotError):
    """
    Trajectory generation failed.
    """
    pass


class ServoLimitError(RobotError):
    """
    Servo exceeded limits.
    """
    pass


class WorkspaceError(RobotError):
    """
    Target outside robot workspace.
    """
    pass


# ==========================================================
# Communication Exceptions
# ==========================================================

class CommunicationError(RobotArmException):
    """
    Base communication exception.
    """
    pass


class ESP32ConnectionError(CommunicationError):
    """
    ESP32 connection failed.
    """
    pass


class ESP32TimeoutError(CommunicationError):
    """
    ESP32 timeout.
    """
    pass


# ==========================================================
# Configuration Exceptions
# ==========================================================

class ConfigurationError(RobotArmException):
    """
    Invalid project configuration.
    """
    pass