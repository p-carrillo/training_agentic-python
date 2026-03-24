from dataclasses import dataclass


@dataclass(slots=True)
class GameSettings:
    music_enabled: bool = True
    sfx_enabled: bool = True
    difficulty: str = "normal"
