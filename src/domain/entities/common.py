from dataclasses import dataclass


@dataclass(slots=True)
class Score:
    value: int = 0


@dataclass(slots=True)
class Lives:
    value: int = 3


@dataclass(slots=True)
class Level:
    value: int = 1
