from typing import Protocol

from domain.entities.game_state import GameState


class RenderPort(Protocol):
    def render(self, state: GameState) -> None:
        ...
