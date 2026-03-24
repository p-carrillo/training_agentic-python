from dataclasses import dataclass


@dataclass(slots=True)
class Bullet:
    x: float
    y: float
    width: int
    height: int
    speed: float
    active: bool = True
