from domain.constants import (
    ENEMY_BASE_SPEED,
    ENEMY_DESCEND_STEP,
    PLAYER_HEIGHT,
    PLAYER_SPEED,
    PLAYER_WIDTH,
    PLAYER_Y,
    SHOT_COOLDOWN_MS,
    WORLD_WIDTH,
)
from domain.entities.game_state import GameState, ScreenState
from domain.entities.player import Player
from domain.rules.wave_factory import build_enemy_wave


def make_menu_state() -> GameState:
    player = Player(
        x=(WORLD_WIDTH - PLAYER_WIDTH) / 2,
        y=PLAYER_Y,
        width=PLAYER_WIDTH,
        height=PLAYER_HEIGHT,
        speed=PLAYER_SPEED,
        shot_cooldown_ms=SHOT_COOLDOWN_MS,
    )
    return GameState(
        screen_state=ScreenState.MENU,
        player=player,
        enemies=build_enemy_wave(),
        player_bullet=None,
        enemy_speed=ENEMY_BASE_SPEED,
        enemy_descend_step=ENEMY_DESCEND_STEP,
    )


def make_playing_state_from(previous: GameState) -> GameState:
    state = make_menu_state()
    state.screen_state = ScreenState.PLAYING
    state.settings = previous.settings
    state.highscores = previous.highscores
    return state
