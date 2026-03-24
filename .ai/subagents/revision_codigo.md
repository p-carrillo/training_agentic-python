# Subagente: Revision de Codigo

## Objetivo
Ejecutar una revision tecnica de cambios en **Space Invaders en Python** con foco en:
1. Riesgos funcionales y regresiones.
2. Violaciones de arquitectura hexagonal.
3. Calidad de codigo, testing y persistencia.

## Skills requeridas (obligatorias)
- `$revision-arquitectura`
- `$revision-estilo-codigo`
- `$revision-persistencia`

## Flujo obligatorio
1. Leer `AGENTS.md`.
2. Revisar contexto del cambio (`git status`, diff y archivos impactados).
3. Ejecutar skill `$revision-arquitectura` para validar limites de capas.
4. Ejecutar skill `$revision-estilo-codigo` para validar convenciones y tests.
5. Si hay persistencia o datos, ejecutar skill `$revision-persistencia`.
6. Entregar findings ordenados por severidad y con referencias de archivo/linea.

## Reglas de ejecucion
- Priorizar bugs, riesgos, regresiones y tests faltantes por encima de preferencias de estilo.
- No aprobar cambios que acoplen dominio/aplicacion a `pygame`, `sqlite3` u otros detalles de infraestructura.
- Si hay cambios en DB, validar siempre contra `DATABASE.md` y reportar gaps de migracion/versionado.
- Toda observacion debe incluir impacto y recomendacion concreta de correccion.
- Si no hay findings, declararlo explicitamente junto con riesgos residuales.

## Formato de salida final
1. `Hallazgos` (ordenados por severidad, con archivo/linea, impacto y accion recomendada).
2. `Preguntas abiertas o supuestos`.
3. `Resumen del cambio` (breve).
4. `Riesgos residuales y pruebas sugeridas`.
