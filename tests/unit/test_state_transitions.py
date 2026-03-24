from application.use_cases.end_game import EndGame
from application.use_cases.pause_game import PauseGame
from application.use_cases.resume_game import ResumeGame
from application.use_cases.start_game import StartGame
from domain.entities.game_state import ScreenState
from domain.rules.state_factory import make_menu_state


class FakePersistence:
    def __init__(self) -> None:
        self.saved: list[tuple[str, int]] = []

    def save_highscore(self, player_name: str, score: int) -> None:
        self.saved.append((player_name, score))

    def list_top_highscores(self, limit: int):  # pragma: no cover
        return []

    def save_settings(self, settings):  # pragma: no cover
        return None

    def load_settings(self):  # pragma: no cover
        return None


def test_state_flow_menu_playing_paused_playing_game_over() -> None:
    state = make_menu_state()
    assert state.screen_state == ScreenState.MENU

    state = StartGame().execute(state)
    assert state.screen_state == ScreenState.PLAYING

    PauseGame().execute(state)
    assert state.screen_state == ScreenState.PAUSED

    ResumeGame().execute(state)
    assert state.screen_state == ScreenState.PLAYING

    persistence = FakePersistence()
    EndGame(persistence).execute(state)
    assert state.screen_state == ScreenState.GAME_OVER
    assert persistence.saved
