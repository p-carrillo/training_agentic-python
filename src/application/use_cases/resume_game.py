from domain.entities.game_state import GameState, ScreenState


class ResumeGame:
    def execute(self, state: GameState) -> None:
        if state.screen_state == ScreenState.PAUSED:
            state.screen_state = ScreenState.PLAYING
