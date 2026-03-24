from domain.entities.settings import GameSettings
from infrastructure.adapters.persistence.sqlite_persistence import SqlitePersistenceAdapter


def test_highscores_are_persisted_sorted(tmp_path) -> None:
    db_path = tmp_path / "game.db"
    repo = SqlitePersistenceAdapter(str(db_path))

    repo.save_highscore("A", 100)
    repo.save_highscore("B", 250)
    repo.save_highscore("C", 175)

    top = repo.list_top_highscores(limit=3)
    assert [item.player_name for item in top] == ["B", "C", "A"]


def test_settings_are_saved_and_loaded(tmp_path) -> None:
    db_path = tmp_path / "settings.db"
    repo = SqlitePersistenceAdapter(str(db_path))

    repo.save_settings(GameSettings(music_enabled=False, sfx_enabled=True, difficulty="hard"))
    loaded = repo.load_settings()

    assert loaded.music_enabled is False
    assert loaded.sfx_enabled is True
    assert loaded.difficulty == "hard"
