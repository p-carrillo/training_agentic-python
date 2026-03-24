from dataclasses import dataclass, field
from enum import Enum

from domain.constants import INITIAL_LIVES
from domain.entities.bullet import Bullet
from domain.entities.common import Level, Lives, Score
from domain.entities.enemy import Enemy
from domain.entities.highscore import HighscoreRecord
from domain.entities.player import Player
from domain.entities.settings import GameSettings


class ScreenState(str, Enum):
    MENU = "MENU"
    PLAYING = "PLAYING"
    PAUSED = "PAUSED"
    GAME_OVER = "GAME_OVER"
    HIGHSCORES = "HIGHSCORES"


@dataclass(slots=True)
class GameState:
    screen_state: ScreenState
    player: Player
    enemies: list[Enemy]
    player_bullet: Bullet | None
    score: Score = field(default_factory=Score)
    lives: Lives = field(default_factory=lambda: Lives(INITIAL_LIVES))
    level: Level = field(default_factory=Level)
    enemy_direction: int = 1
    enemy_speed: float = 70.0
    enemy_descend_step: float = 18.0
    highscores: list[HighscoreRecord] = field(default_factory=list)
    settings: GameSettings = field(default_factory=GameSettings)
    highscore_saved: bool = False
