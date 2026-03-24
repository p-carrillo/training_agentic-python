import time

from application.ports.input_port import InputIntent
from application.use_cases.apply_input import ApplyInput
from application.use_cases.end_game import EndGame
from application.use_cases.pause_game import PauseGame
from application.use_cases.process_frame import ProcessFrame
from application.use_cases.resume_game import ResumeGame
from application.use_cases.show_highscores import ShowHighscores
from application.use_cases.start_game import StartGame
from domain.entities.game_state import ScreenState
from domain.rules.state_factory import make_menu_state
from infrastructure.adapters.input.pygame_input_adapter import PygameInputAdapter
from infrastructure.adapters.persistence.sqlite_persistence import SqlitePersistenceAdapter
from infrastructure.adapters.render.pygame_render_adapter import PygameRenderAdapter
from infrastructure.adapters.time.fixed_fps_time_adapter import FixedFpsTimeAdapter


class GameApp:
    def __init__(self) -> None:
        self.persistence = SqlitePersistenceAdapter()
        self.input_adapter = PygameInputAdapter()
        self.render_adapter = PygameRenderAdapter()
        self.time_adapter = FixedFpsTimeAdapter(fps=60)

        self.start_game = StartGame()
        self.apply_input = ApplyInput()
        self.process_frame = ProcessFrame()
        self.pause_game = PauseGame()
        self.resume_game = ResumeGame()
        self.end_game = EndGame(self.persistence)
        self.show_highscores = ShowHighscores(self.persistence)

        self.state = make_menu_state()
        self.state.settings = self.persistence.load_settings()

    def run(self) -> None:
        running = True
        while running:
            self.time_adapter.tick()
            intents = self.input_adapter.poll_intents()
            now_ms = int(time.time() * 1000)

            running = self._handle_global_intents(intents)
            if not running:
                break
            self._handle_state_transitions(intents)
            self.apply_input.execute(self.state, intents, now_ms)

            if self.state.screen_state == ScreenState.PLAYING:
                game_over = self.process_frame.execute(self.state, self.time_adapter.delta_ms)
                if game_over:
                    self.end_game.execute(self.state)

            self.render_adapter.render(self.state)

        self.persistence.save_settings(self.state.settings)

    def _handle_global_intents(self, intents: list[InputIntent]) -> bool:
        # On window close, input adapter emits both PAUSE + CONFIRM.
        should_quit = InputIntent.CONFIRM in intents and InputIntent.PAUSE in intents
        return not should_quit

    def _handle_state_transitions(self, intents: list[InputIntent]) -> None:
        if self.state.screen_state == ScreenState.MENU and InputIntent.CONFIRM in intents:
            self.state = self.start_game.execute(self.state)
            return

        if self.state.screen_state == ScreenState.PLAYING and InputIntent.PAUSE in intents:
            self.pause_game.execute(self.state)
            return

        if self.state.screen_state == ScreenState.PAUSED and (
            InputIntent.PAUSE in intents or InputIntent.CONFIRM in intents
        ):
            self.resume_game.execute(self.state)
            return

        if self.state.screen_state == ScreenState.GAME_OVER and InputIntent.CONFIRM in intents:
            self.show_highscores.execute(self.state)
            return

        if self.state.screen_state == ScreenState.HIGHSCORES and InputIntent.CONFIRM in intents:
            self.state = make_menu_state()
            self.state.settings = self.persistence.load_settings()


def main() -> None:
    app = GameApp()
    app.run()


if __name__ == "__main__":
    main()
