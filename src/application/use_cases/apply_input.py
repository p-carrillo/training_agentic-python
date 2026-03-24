from application.ports.input_port import InputIntent
from domain.constants import BULLET_HEIGHT, BULLET_SPEED, BULLET_WIDTH, WORLD_WIDTH
from domain.entities.bullet import Bullet
from domain.entities.game_state import GameState, ScreenState


class ApplyInput:
    def execute(self, state: GameState, intents: list[InputIntent], now_ms: int) -> None:
        for intent in intents:
            if state.screen_state == ScreenState.MENU:
                continue
            if state.screen_state == ScreenState.PAUSED and intent in (InputIntent.MOVE_LEFT, InputIntent.MOVE_RIGHT, InputIntent.STOP, InputIntent.FIRE):
                continue
            if state.screen_state in (ScreenState.GAME_OVER, ScreenState.HIGHSCORES):
                continue

            if intent == InputIntent.MOVE_LEFT:
                state.player.direction = -1
            elif intent == InputIntent.MOVE_RIGHT:
                state.player.direction = 1
            elif intent == InputIntent.STOP:
                state.player.direction = 0
            elif intent == InputIntent.FIRE:
                can_shoot = (
                    state.player_bullet is None
                    and now_ms - state.player.last_shot_ms >= state.player.shot_cooldown_ms
                )
                if can_shoot:
                    state.player.last_shot_ms = now_ms
                    state.player_bullet = Bullet(
                        x=state.player.x + (state.player.width - BULLET_WIDTH) / 2,
                        y=state.player.y - BULLET_HEIGHT,
                        width=BULLET_WIDTH,
                        height=BULLET_HEIGHT,
                        speed=BULLET_SPEED,
                    )

        state.player.x = max(0, min(state.player.x, WORLD_WIDTH - state.player.width))
