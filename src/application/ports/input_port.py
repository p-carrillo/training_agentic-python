from enum import Enum
from typing import Protocol


class InputIntent(str, Enum):
    MOVE_LEFT = "MOVE_LEFT"
    MOVE_RIGHT = "MOVE_RIGHT"
    STOP = "STOP"
    FIRE = "FIRE"
    PAUSE = "PAUSE"
    CONFIRM = "CONFIRM"


class InputPort(Protocol):
    def poll_intents(self) -> list[InputIntent]:
        ...
