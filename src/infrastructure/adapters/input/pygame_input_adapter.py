from application.ports.input_port import InputIntent, InputPort


class PygameInputAdapter(InputPort):
    KEYDOWN = "KEYDOWN"
    KEYUP = "KEYUP"

    _KEY_TO_INTENT = {
        "LEFT": InputIntent.MOVE_LEFT,
        "RIGHT": InputIntent.MOVE_RIGHT,
        "SPACE": InputIntent.FIRE,
        "P": InputIntent.PAUSE,
        "RETURN": InputIntent.CONFIRM,
    }

    def translate_event(self, event_type: str, key_name: str) -> list[InputIntent]:
        key = key_name.upper()
        if event_type == self.KEYUP and key in {"LEFT", "RIGHT"}:
            return [InputIntent.STOP]
        if event_type != self.KEYDOWN:
            return []
        intent = self._KEY_TO_INTENT.get(key)
        return [intent] if intent else []

    def poll_intents(self) -> list[InputIntent]:
        try:
            import pygame
        except ModuleNotFoundError:
            return []

        intents: list[InputIntent] = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                intents.append(InputIntent.PAUSE)
                intents.append(InputIntent.CONFIRM)
                continue
            if event.type == pygame.KEYDOWN:
                key_name = pygame.key.name(event.key).upper()
                intents.extend(self.translate_event(self.KEYDOWN, key_name))
            elif event.type == pygame.KEYUP:
                key_name = pygame.key.name(event.key).upper()
                intents.extend(self.translate_event(self.KEYUP, key_name))
        return intents
