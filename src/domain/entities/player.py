from dataclasses import dataclass


@dataclass(slots=True)
class Player:
    x: float
    y: float
    width: int
    height: int
    speed: float
    direction: int = 0
    shot_cooldown_ms: int = 300
    last_shot_ms: int = -99999
