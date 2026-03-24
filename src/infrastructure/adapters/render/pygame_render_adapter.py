from domain.constants import WORLD_HEIGHT, WORLD_WIDTH
from domain.entities.game_state import GameState, ScreenState


class PygameRenderAdapter:
    def __init__(self) -> None:
        try:
            import pygame
        except ModuleNotFoundError as exc:
            raise RuntimeError("pygame is required to run the renderer") from exc

        self._pygame = pygame
        pygame.init()
        self._screen = pygame.display.set_mode((WORLD_WIDTH, WORLD_HEIGHT))
        pygame.display.set_caption("Space Invaders Hex")
        self._font = pygame.font.SysFont("couriernew", 24)

    def render(self, state: GameState) -> None:
        pygame = self._pygame
        self._screen.fill((10, 10, 24))

        if state.screen_state == ScreenState.MENU:
            self._draw_centered("SPACE INVADERS", y=200)
            self._draw_centered("ENTER para empezar", y=260)
        elif state.screen_state == ScreenState.HIGHSCORES:
            self._draw_centered("HIGHSCORES", y=80)
            for idx, hs in enumerate(state.highscores[:10], 1):
                line = f"{idx:02d}. {hs.player_name:<10} {hs.score:>5}"
                self._blit_text(line, 220, 120 + idx * 30)
            self._draw_centered("ENTER para menu", y=540)
        else:
            self._draw_playfield(state)
            if state.screen_state == ScreenState.PAUSED:
                self._draw_centered("PAUSA", y=280)
            elif state.screen_state == ScreenState.GAME_OVER:
                self._draw_centered("GAME OVER", y=260)
                self._draw_centered("ENTER para highscores", y=300)

        pygame.display.flip()

    def _draw_playfield(self, state: GameState) -> None:
        pygame = self._pygame
        pygame.draw.rect(
            self._screen,
            (80, 220, 120),
            (state.player.x, state.player.y, state.player.width, state.player.height),
        )
        if state.player_bullet and state.player_bullet.active:
            pygame.draw.rect(
                self._screen,
                (250, 250, 90),
                (
                    state.player_bullet.x,
                    state.player_bullet.y,
                    state.player_bullet.width,
                    state.player_bullet.height,
                ),
            )

        for enemy in state.enemies:
            if not enemy.alive:
                continue
            pygame.draw.rect(
                self._screen,
                (210, 70, 70),
                (enemy.x, enemy.y, enemy.width, enemy.height),
            )

        hud = f"Score: {state.score.value}   Lives: {state.lives.value}   Level: {state.level.value}"
        self._blit_text(hud, 20, 14)
        self._blit_text("P: pausa", 640, 14)

    def _draw_centered(self, text: str, y: int) -> None:
        surface = self._font.render(text, True, (220, 220, 220))
        rect = surface.get_rect(center=(WORLD_WIDTH // 2, y))
        self._screen.blit(surface, rect)

    def _blit_text(self, text: str, x: int, y: int) -> None:
        surface = self._font.render(text, True, (220, 220, 220))
        self._screen.blit(surface, (x, y))
