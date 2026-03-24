import sqlite3
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path

from application.ports.persistence_port import PersistencePort
from domain.entities.highscore import HighscoreRecord
from domain.entities.settings import GameSettings


class SqlitePersistenceAdapter(PersistencePort):
    def __init__(self, db_path: str = "space_invaders.db") -> None:
        self._db_path = Path(db_path)
        self._migrate()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self._db_path)
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _migrate(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version INTEGER PRIMARY KEY
                )
                """
            )
            exists = conn.execute(
                "SELECT 1 FROM schema_migrations WHERE version = 1"
            ).fetchone()
            if exists:
                return

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS highscores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    player_name TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS settings (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    music_enabled INTEGER NOT NULL DEFAULT 1,
                    sfx_enabled INTEGER NOT NULL DEFAULT 1,
                    difficulty TEXT NOT NULL DEFAULT 'normal'
                )
                """
            )
            conn.execute(
                """
                INSERT INTO settings (id, music_enabled, sfx_enabled, difficulty)
                VALUES (1, 1, 1, 'normal')
                ON CONFLICT(id) DO NOTHING
                """
            )
            conn.execute("INSERT INTO schema_migrations(version) VALUES (1)")

    def save_highscore(self, player_name: str, score: int) -> None:
        safe_name = player_name.strip()[:20] or "PLAYER"
        safe_score = max(0, score)
        created_at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO highscores (player_name, score, created_at)
                VALUES (?, ?, ?)
                """,
                (safe_name, safe_score, created_at),
            )

    def list_top_highscores(self, limit: int) -> list[HighscoreRecord]:
        safe_limit = max(1, min(limit, 100))
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT player_name, score, created_at
                FROM highscores
                ORDER BY score DESC, id ASC
                LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return [
            HighscoreRecord(player_name=row[0], score=row[1], created_at=row[2])
            for row in rows
        ]

    def save_settings(self, settings: GameSettings) -> None:
        difficulty = settings.difficulty if settings.difficulty in {"easy", "normal", "hard"} else "normal"
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO settings (id, music_enabled, sfx_enabled, difficulty)
                VALUES (1, ?, ?, ?)
                ON CONFLICT(id)
                DO UPDATE SET
                    music_enabled = excluded.music_enabled,
                    sfx_enabled = excluded.sfx_enabled,
                    difficulty = excluded.difficulty
                """,
                (int(settings.music_enabled), int(settings.sfx_enabled), difficulty),
            )

    def load_settings(self) -> GameSettings:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT music_enabled, sfx_enabled, difficulty
                FROM settings
                WHERE id = 1
                """
            ).fetchone()
        if row is None:
            return GameSettings()
        return GameSettings(
            music_enabled=bool(row[0]),
            sfx_enabled=bool(row[1]),
            difficulty=row[2],
        )
