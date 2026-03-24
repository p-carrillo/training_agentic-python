# DATABASE.md

## Tecnologia de Persistencia
Usaremos **SQLite** como motor de persistencia local para el proyecto.
Objetivo: simple, portable, sin servidor externo para desarrollo inicial.

## Alcance de Persistencia
- Highscores
- Configuracion basica del jugador (opciones)
- Estado minimo de partida (si se habilita guardado/carga)

## Principios de Integracion
- La aplicacion accede a persistencia solo mediante `PersistencePort`.
- `sqlite3` vive exclusivamente en infraestructura.
- No incrustar SQL en dominio ni en casos de uso.

## Esquema Inicial Propuesto

### Tabla `highscores`
- `id` INTEGER PRIMARY KEY AUTOINCREMENT
- `player_name` TEXT NOT NULL
- `score` INTEGER NOT NULL
- `created_at` TEXT NOT NULL

### Tabla `settings`
- `id` INTEGER PRIMARY KEY CHECK (id = 1)
- `music_enabled` INTEGER NOT NULL DEFAULT 1
- `sfx_enabled` INTEGER NOT NULL DEFAULT 1
- `difficulty` TEXT NOT NULL DEFAULT 'normal'

### Tabla `saved_games` (opcional)
- `id` INTEGER PRIMARY KEY AUTOINCREMENT
- `slot` INTEGER NOT NULL UNIQUE
- `state_json` TEXT NOT NULL
- `updated_at` TEXT NOT NULL

## Reglas de Datos
- Tiempos en formato ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`).
- Validar rangos de score y nombres antes de persistir.
- Migraciones versionadas (aunque sean SQL simples).

## Operaciones Minimas del Repositorio
- `save_highscore(player_name: str, score: int) -> None`
- `list_top_highscores(limit: int) -> list[Highscore]`
- `save_settings(settings: GameSettings) -> None`
- `load_settings() -> GameSettings`
- `save_game(slot: int, state: GameStateSnapshot) -> None` (opcional)
- `load_game(slot: int) -> GameStateSnapshot | None` (opcional)

## Transacciones y Concurrencia
- Usar transacciones explicitas para operaciones de escritura.
- Minimizar tiempo de bloqueo.
- Preparar el diseño para que, si en el futuro se migra a otro motor, no cambie la API de aplicacion.

