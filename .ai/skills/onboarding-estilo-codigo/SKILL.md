# Skill: onboarding-estilo-codigo

## Cuando usar esta skill
Usar cuando una persona nueva necesita adoptar rapidamente convenciones de codigo, SOLID y politica de testing del proyecto.

## Fuentes obligatorias
- `AGENTS.md`
- `CODING.md`

## Pasos
1. Resumir estandares de herramientas (`black`, `ruff`, `mypy`, `pytest`).
2. Explicar convenciones clave (type hints, funciones pequenas, SRP, DIP).
3. Aterrizar reglas en ejemplos del repo (casos de uso, puertos, adapters).
4. Explicar estrategia de tests unitarios vs integracion en este proyecto.
5. Entregar checklist de Definition of Done adaptada a PRs pequenos.

## Formato de salida
1. `Estandares de codigo`
2. `SOLID aplicado en Space Invaders`
3. `Testing esperado`
4. `DoD para contribuir`
5. `Anti-patrones a evitar`

## Restricciones
- No recomendar logica de negocio en UI/adapters.
- No aceptar cambios sin tests cuando alteren comportamiento.
- Priorizar claridad y mantenibilidad sobre optimizaciones prematuras.

