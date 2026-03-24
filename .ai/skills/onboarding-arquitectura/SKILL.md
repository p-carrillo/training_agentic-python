# Skill: onboarding-arquitectura

## Cuando usar esta skill
Usar cuando una persona nueva necesita entender la arquitectura hexagonal del proyecto y como navegar capas, puertos y adapters sin romper contratos.

## Fuentes obligatorias
- `AGENTS.md`
- `ARCHITECTURE.md`

## Pasos
1. Explicar objetivo de arquitectura en 3-5 lineas.
2. Mapear capas actuales a rutas reales del repo (`src/domain`, `src/application`, `src/infrastructure`, `src/bootstrap`).
3. Identificar puertos activos y su rol (`InputPort`, `RenderPort`, `PersistencePort`, `TimePort`).
4. Explicar flujo de frame del juego desde input hasta render.
5. Cerrar con una checklist corta de "que si" y "que no" al contribuir.

## Formato de salida
1. `Resumen de arquitectura`
2. `Mapa de capas y carpetas`
3. `Puertos y responsabilidades`
4. `Flujo end-to-end del frame`
5. `Checklist de contribucion`

## Restricciones
- No mezclar infraestructura dentro de dominio o aplicacion.
- No recomendar cambios que acoplen casos de uso a `pygame` o `sqlite3`.

