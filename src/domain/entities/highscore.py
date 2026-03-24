from dataclasses import dataclass


@dataclass(slots=True)
class HighscoreRecord:
    player_name: str
    score: int
    created_at: str
