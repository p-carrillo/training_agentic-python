from application.use_cases.process_frame import ProcessFrame
from domain.constants import PLAYER_Y, POINTS_PER_ENEMY
from domain.entities.bullet import Bullet
from domain.entities.enemy import Enemy
from domain.rules.state_factory import make_menu_state, make_playing_state_from


def test_collision_enemy_hit_increases_score_and_consumes_bullet() -> None:
    state = make_playing_state_from(make_menu_state())
    state.enemies = [Enemy(x=100, y=100, width=32, height=24)]
    state.player_bullet = Bullet(x=104, y=110, width=4, height=12, speed=0)

    game_over = ProcessFrame().execute(state, delta_ms=16)

    assert game_over is False
    assert state.score.value == POINTS_PER_ENEMY
    assert state.player_bullet is None
    assert state.enemies[0].alive is False


def test_life_loss_when_enemy_invades_player_line() -> None:
    state = make_playing_state_from(make_menu_state())
    state.lives.value = 3
    state.enemies = [Enemy(x=60, y=PLAYER_Y - 20, width=32, height=24)]

    game_over = ProcessFrame().execute(state, delta_ms=16)

    assert game_over is False
    assert state.lives.value == 2


def test_level_up_when_wave_is_cleared() -> None:
    state = make_playing_state_from(make_menu_state())
    state.enemies = []
    previous_speed = state.enemy_speed

    game_over = ProcessFrame().execute(state, delta_ms=16)

    assert game_over is False
    assert state.level.value == 2
    assert state.enemy_speed > previous_speed
    assert len(state.enemies) > 0
