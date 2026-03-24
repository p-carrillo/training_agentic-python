from domain.constants import (
    ENEMY_SPEED_MULTIPLIER_PER_LEVEL,
    PLAYER_Y,
    POINTS_PER_ENEMY,
    WORLD_WIDTH,
)
from domain.entities.game_state import GameState
from domain.rules.collision import intersects
from domain.rules.wave_factory import build_enemy_wave


class ProcessFrame:
    def execute(self, state: GameState, delta_ms: int) -> bool:
        """
        Returns True when game over condition was reached.
        """
        if state.player.direction != 0:
            state.player.x += state.player.direction * state.player.speed * (delta_ms / 1000)
            state.player.x = max(0, min(state.player.x, WORLD_WIDTH - state.player.width))

        if state.player_bullet and state.player_bullet.active:
            state.player_bullet.y -= state.player_bullet.speed * (delta_ms / 1000)
            if state.player_bullet.y + state.player_bullet.height < 0:
                state.player_bullet.active = False
                state.player_bullet = None

        alive_enemies = [enemy for enemy in state.enemies if enemy.alive]
        if not alive_enemies:
            state.level.value += 1
            state.enemy_speed *= ENEMY_SPEED_MULTIPLIER_PER_LEVEL
            state.enemies = build_enemy_wave()
            state.player_bullet = None
            return False

        edge_hit = False
        horizontal_shift = state.enemy_direction * state.enemy_speed * (delta_ms / 1000)
        for enemy in alive_enemies:
            next_x = enemy.x + horizontal_shift
            if next_x <= 0 or next_x + enemy.width >= WORLD_WIDTH:
                edge_hit = True
                break

        if edge_hit:
            state.enemy_direction *= -1
            for enemy in alive_enemies:
                enemy.y += state.enemy_descend_step
        else:
            for enemy in alive_enemies:
                enemy.x += horizontal_shift

        if state.player_bullet and state.player_bullet.active:
            for enemy in alive_enemies:
                if intersects(
                    state.player_bullet.x,
                    state.player_bullet.y,
                    state.player_bullet.width,
                    state.player_bullet.height,
                    enemy.x,
                    enemy.y,
                    enemy.width,
                    enemy.height,
                ):
                    enemy.alive = False
                    state.score.value += POINTS_PER_ENEMY
                    state.player_bullet.active = False
                    state.player_bullet = None
                    break

        for enemy in [enemy for enemy in state.enemies if enemy.alive]:
            if enemy.y + enemy.height >= PLAYER_Y:
                state.lives.value -= 1
                if state.lives.value <= 0:
                    return True
                state.enemies = build_enemy_wave()
                state.player_bullet = None
                return False
            if intersects(
                state.player.x,
                state.player.y,
                state.player.width,
                state.player.height,
                enemy.x,
                enemy.y,
                enemy.width,
                enemy.height,
            ):
                state.lives.value -= 1
                if state.lives.value <= 0:
                    return True
                state.enemies = build_enemy_wave()
                state.player_bullet = None
                return False

        return False
