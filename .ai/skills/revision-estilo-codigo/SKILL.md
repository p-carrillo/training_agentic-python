# Skill: revision-estilo-codigo

## Cuando usar esta skill
Usar en revisiones de PR/cambios para validar calidad de codigo, SOLID, mantenibilidad y cobertura de tests.

## Fuentes obligatorias
- `AGENTS.md`
- `CODING.md`
- Archivos modificados y tests relacionados

## Pasos
1. Revisar cumplimiento de convenciones (type hints, funciones pequenas, nombres semanticos).
2. Evaluar principios SOLID aplicados al cambio (especialmente SRP y DIP).
3. Verificar que cambios de comportamiento incluyan tests unitarios/integracion.
4. Identificar anti-patrones (god objects, logica de negocio en UI/adapters, excepciones silenciadas).
5. Clasificar findings por severidad y proponer correccion minima viable.

## Formato de salida
1. `Hallazgos de calidad y diseno`
2. `Cobertura de tests y gaps`
3. `Riesgos de regresion`
4. `Recomendaciones para merge seguro`

## Restricciones
- No bloquear por preferencias cosmeticas si no impactan mantenibilidad.
- No aprobar cambios de comportamiento sin evidencia de pruebas.

