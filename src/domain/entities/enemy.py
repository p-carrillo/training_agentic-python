from dataclasses import dataclass


@dataclass(slots=True)
class Enemy:
    x: float
    y: float
    width: int
    height: int
    alive: bool = True
