"""
==========================================================
RobotArmAI - Robot State Machine
----------------------------------------------------------
Defines the robot operating states and provides a simple
Finite State Machine (FSM) for controlling robot behavior.

Author : Chitranshu
==========================================================
"""

from enum import Enum, auto


# ==========================================================
# Robot States
# ==========================================================

class RobotState(Enum):
    """
    All possible robot states.
    """

    BOOT = auto()

    INITIALIZING = auto()

    READY = auto()

    SEARCHING = auto()

    TARGET_FOUND = auto()

    PLANNING = auto()

    MOVING = auto()

    VERIFYING = auto()

    GRABBING = auto()

    LIFTING = auto()

    PLACING = auto()

    RETURNING_HOME = auto()

    STOPPED = auto()

    ERROR = auto()


# ==========================================================
# Robot State Machine
# ==========================================================

class RobotStateMachine:
    """
    Controls the current state of the robot.
    """

    def __init__(self):

        self.current_state = RobotState.BOOT

        self.previous_state = None

    # ------------------------------------------------------

    def get_state(self):
        """
        Returns current robot state.
        """
        return self.current_state

    # ------------------------------------------------------

    def set_state(self, new_state: RobotState):
        """
        Change robot state.
        """

        if not isinstance(new_state, RobotState):
            raise ValueError("Invalid Robot State")

        self.previous_state = self.current_state

        self.current_state = new_state

    # ------------------------------------------------------

    def get_previous_state(self):
        """
        Returns previous robot state.
        """

        return self.previous_state

    # ------------------------------------------------------

    def reset(self):
        """
        Reset robot back to BOOT state.
        """

        self.previous_state = None

        self.current_state = RobotState.BOOT

    # ------------------------------------------------------

    def is_ready(self):

        return self.current_state == RobotState.READY

    # ------------------------------------------------------

    def is_busy(self):

        return self.current_state in {

            RobotState.SEARCHING,

            RobotState.PLANNING,

            RobotState.MOVING,

            RobotState.VERIFYING,

            RobotState.GRABBING,

            RobotState.LIFTING,

            RobotState.PLACING,

            RobotState.RETURNING_HOME

        }

    # ------------------------------------------------------

    def has_error(self):

        return self.current_state == RobotState.ERROR

    # ------------------------------------------------------

    def stop(self):

        self.set_state(RobotState.STOPPED)