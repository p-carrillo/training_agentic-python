from domain.entities.game_state import GameState
from domain.rules.state_factory import make_playing_state_from


class StartGame:
    def execute(self, current_state: GameState) -> GameState:
        return make_playing_state_from(current_state)
