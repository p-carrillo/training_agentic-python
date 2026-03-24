# Skill: onboarding-persistencia

## Cuando usar esta skill
Usar cuando hay que explicar la capa de persistencia, el contrato de `PersistencePort` y las reglas SQLite del proyecto.

## Fuentes obligatorias
- `AGENTS.md`
- `ARCHITECTURE.md`
- `DATABASE.md`
- `src/application/ports/persistence_port.py`
- `src/infrastructure/adapters/persistence/sqlite_persistence.py`

## Pasos
1. Explicar por que persistencia se abstrae via puerto.
2. Relacionar operaciones minimas de repositorio con metodos concretos actuales.
3. Describir tablas y reglas de datos esperadas (highscores/settings/saved_games).
4. Explicar donde validar datos (aplicacion/dominio) y donde capturar errores tecnicos (infra).
5. Cerrar con riesgos comunes de acoplamiento y como evitarlos.

## Formato de salida
1. `Contrato de persistencia`
2. `Implementacion actual en infraestructura`
3. `Reglas de datos y transacciones`
4. `Errores comunes y mitigaciones`
5. `Checklist antes de tocar DB`

## Restricciones
- No poner SQL en dominio ni en casos de uso.
- Mantener tiempos en formato ISO 8601 UTC.
- Si faltan migraciones/versionado, marcarlo explicitamente como gap tecnico.

