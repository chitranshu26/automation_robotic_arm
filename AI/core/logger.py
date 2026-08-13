"""
==========================================================
RobotArmAI - Logging System
----------------------------------------------------------
Provides centralized logging for the entire project.

Author : Chitranshu
==========================================================
"""

import logging
from pathlib import Path


# ==========================================================
# Log Directory
# ==========================================================

LOG_DIRECTORY = Path(__file__).parent.parent / "logs"

LOG_DIRECTORY.mkdir(exist_ok=True)


# ==========================================================
# Logger Factory
# ==========================================================

def create_logger(name: str, filename: str):
    """
    Creates and returns a configured logger.

    Parameters
    ----------
    name : str
        Logger name.

    filename : str
        Log file name.

    Returns
    -------
    logging.Logger
    """

    logger = logging.getLogger(name)

    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(

        "%(asctime)s | %(levelname)s | %(message)s",

        datefmt="%Y-%m-%d %H:%M:%S"

    )

    file_handler = logging.FileHandler(

        LOG_DIRECTORY / filename,

        encoding="utf-8"

    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger


# ==========================================================
# Project Loggers
# ==========================================================

robot_logger = create_logger(

    "Robot",

    "robot.log"

)

camera_logger = create_logger(

    "Camera",

    "camera.log"

)

vision_logger = create_logger(

    "Vision",

    "vision.log"
    
)

error_logger = create_logger(

    "Errors",

    "errors.log"

)