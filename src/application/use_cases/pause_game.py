from domain.entities.game_state import GameState, ScreenState


class PauseGame:
    def execute(self, state: GameState) -> None:
        if state.screen_state == ScreenState.PLAYING:
            state.screen_state = ScreenState.PAUSED
