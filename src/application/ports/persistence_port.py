from typing import Protocol

from domain.entities.highscore import HighscoreRecord
from domain.entities.settings import GameSettings


class PersistencePort(Protocol):
    def save_highscore(self, player_name: str, score: int) -> None:
        ...

    def list_top_highscores(self, limit: int) -> list[HighscoreRecord]:
        ...

    def save_settings(self, settings: GameSettings) -> None:
        ...

    def load_settings(self) -> GameSettings:
        ...
