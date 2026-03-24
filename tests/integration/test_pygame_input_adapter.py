from application.ports.input_port import InputIntent
from infrastructure.adapters.input.pygame_input_adapter import PygameInputAdapter


def test_pygame_mapping_translate_event() -> None:
    adapter = PygameInputAdapter()

    assert adapter.translate_event(adapter.KEYDOWN, "left") == [InputIntent.MOVE_LEFT]
    assert adapter.translate_event(adapter.KEYDOWN, "right") == [InputIntent.MOVE_RIGHT]
    assert adapter.translate_event(adapter.KEYDOWN, "space") == [InputIntent.FIRE]
    assert adapter.translate_event(adapter.KEYUP, "right") == [InputIntent.STOP]
