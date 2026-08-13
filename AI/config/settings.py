"""
==========================================================
RobotArmAI - Global Configuration
----------------------------------------------------------
Central configuration file for the entire project.

Author : Chitranshu
==========================================================
"""

from pathlib import Path


# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

AI_ROOT = PROJECT_ROOT / "AI"

MODEL_DIRECTORY = AI_ROOT / "models"

DATASET_DIRECTORY = AI_ROOT / "datasets"

LOG_DIRECTORY = AI_ROOT / "logs"


# ==========================================================
# Camera Settings
# ==========================================================

CAMERA_INDEX = 0

FRAME_WIDTH = 1280

FRAME_HEIGHT = 720

FPS = 30


# ==========================================================
# AI Model Settings
# ==========================================================

YOLO_MODEL = MODEL_DIRECTORY / "yolov8n.pt"

MODEL_PATH = "AI/models/yolov8n.pt"

CUSTOM_MODEL = MODEL_DIRECTORY / "custom.pt"

CONFIDENCE_THRESHOLD = 0.50

IOU_THRESHOLD = 0.45

MAX_DETECTIONS = 10


# ==========================================================
# ESP32 Settings
# ==========================================================

ESP32_IP = "192.168.4.1"

ESP32_PORT = 80

REQUEST_TIMEOUT = 5


# ==========================================================
# Robot Settings
# ==========================================================

SERVO_COUNT = 6

HOME_SPEED = 30

DEFAULT_SPEED = 40

MAX_SPEED = 100


# ==========================================================
# Motion Settings
# ==========================================================

TRAJECTORY_STEP = 2

MOTION_DELAY = 0.02

VERIFY_POSITION = True


# ==========================================================
# Logging
# ==========================================================

ENABLE_LOGGING = True

LOG_LEVEL = "INFO"


# ==========================================================
# Application
# ==========================================================

APPLICATION_NAME = "RobotArmAI"

VERSION = "1.0.0"

AUTHOR = "Chitranshu"