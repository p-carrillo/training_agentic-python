from application.ports.persistence_port import PersistencePort
from domain.entities.game_state import GameState, ScreenState


class ShowHighscores:
    def __init__(self, persistence: PersistencePort) -> None:
        self._persistence = persistence

    def execute(self, state: GameState, limit: int = 10) -> None:
        state.highscores = self._persistence.list_top_highscores(limit)
        state.screen_state = ScreenState.HIGHSCORES
