from domain.constants import (
    ENEMY_COLS,
    ENEMY_HEIGHT,
    ENEMY_ROWS,
    ENEMY_WIDTH,
    ENEMY_X_SPACING,
    ENEMY_X_START,
    ENEMY_Y_SPACING,
    ENEMY_Y_START,
)
from domain.entities.enemy import Enemy


def build_enemy_wave(rows: int = ENEMY_ROWS, cols: int = ENEMY_COLS) -> list[Enemy]:
    enemies: list[Enemy] = []
    for row in range(rows):
        for col in range(cols):
            enemies.append(
                Enemy(
                    x=ENEMY_X_START + col * ENEMY_X_SPACING,
                    y=ENEMY_Y_START + row * ENEMY_Y_SPACING,
                    width=ENEMY_WIDTH,
                    height=ENEMY_HEIGHT,
                )
            )
    return enemies
