# ARCHITECTURE.md

## Vision
Construiremos Space Invaders con **arquitectura hexagonal (Ports and Adapters)** para separar:
- reglas del juego (dominio),
- casos de uso (aplicacion),
- y detalles tecnicos (infraestructura/UI).

Esto permite evolucionar motor grafico, persistencia o entrada de usuario sin romper la logica central.

## Capas

### 1) Dominio (Core)
Contiene reglas puras del juego:
- entidades: `Player`, `Enemy`, `Bullet`, `Level`, `GameState`
- value objects: posiciones, velocidades, limites
- reglas: colisiones, movimiento, condiciones de victoria/derrota, puntuacion base

No depende de librerias externas.

### 2) Aplicacion (Use Cases)
Orquesta flujos del juego:
- iniciar partida
- procesar tick/frame
- aplicar input del jugador
- pausar/reanudar/finalizar
- guardar y cargar progreso/puntuaciones

Depende de puertos (interfaces), no de implementaciones concretas.

### 3) Infraestructura (Adapters)
Implementaciones tecnicas:
- render/input (ej. Pygame)
- persistencia SQLite
- reloj/timing del bucle
- logging/configuracion

Puede depender de frameworks y librerias.

## Puertos (Interfaces)
- `InputPort`: traduce eventos de teclado/control.
- `RenderPort`: dibuja estado de juego en pantalla.
- `PersistencePort`: guarda/carga partidas y highscores.
- `AudioPort` (opcional): sonidos y musica.
- `TimePort`: controla delta time y ticks.

## Flujo General
1. Adapter de input captura evento.
2. Caso de uso transforma evento en intencion.
3. Dominio actualiza estado con reglas puras.
4. Caso de uso solicita render del nuevo estado via `RenderPort`.
5. Si aplica, caso de uso persiste datos via `PersistencePort`.

## Estructura Sugerida de Carpetas
```text
src/
  domain/
    entities/
    rules/
    value_objects/
  application/
    use_cases/
    ports/
  infrastructure/
    adapters/
      input/
      render/
      persistence/
      audio/
  bootstrap/
    main.py
tests/
  unit/
  integration/
```

## Reglas Arquitectonicas
- Dependencias solo hacia adentro (infra -> aplicacion -> dominio).
- Dominio sin imports de `pygame`, `sqlite3` u otras libs de infraestructura.
- Casos de uso deben ser testeables con dobles/mocks de puertos.
- Adapters intercambiables sin alterar dominio.

