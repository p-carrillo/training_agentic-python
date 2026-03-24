from application.ports.input_port import InputIntent
from application.use_cases.apply_input import ApplyInput
from domain.rules.state_factory import make_menu_state, make_playing_state_from


def test_shot_cooldown_is_enforced() -> None:
    state = make_playing_state_from(make_menu_state())
    use_case = ApplyInput()

    use_case.execute(state, [InputIntent.FIRE], now_ms=1_000)
    assert state.player_bullet is not None

    state.player_bullet = None
    use_case.execute(state, [InputIntent.FIRE], now_ms=1_100)
    assert state.player_bullet is None

    use_case.execute(state, [InputIntent.FIRE], now_ms=1_350)
    assert state.player_bullet is not None
