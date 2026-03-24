from application.ports.persistence_port import PersistencePort
from domain.entities.game_state import GameState, ScreenState


class EndGame:
    def __init__(self, persistence: PersistencePort, player_name: str = "PLAYER") -> None:
        self._persistence = persistence
        self._player_name = player_name

    def execute(self, state: GameState) -> None:
        state.screen_state = ScreenState.GAME_OVER
        if not state.highscore_saved:
            self._persistence.save_highscore(self._player_name, state.score.value)
            state.highscore_saved = True
