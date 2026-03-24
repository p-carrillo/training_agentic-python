# Skill: revision-arquitectura

## Cuando usar esta skill
Usar cuando se revisan cambios y se necesita validar que respetan la arquitectura hexagonal del proyecto.

## Fuentes obligatorias
- `AGENTS.md`
- `ARCHITECTURE.md`
- Archivos modificados en el diff

## Pasos
1. Identificar archivos impactados por capa (`domain`, `application`, `infrastructure`, `bootstrap`).
2. Verificar direccion de dependencias (solo hacia adentro).
3. Detectar acoplamientos indebidos a framework o DB en dominio/aplicacion.
4. Validar que cada cambio funcional este mapeado a un caso de uso de aplicacion.
5. Reportar hallazgos con severidad, impacto y accion concreta.

## Formato de salida
1. `Chequeo de limites por capa`
2. `Violaciones arquitectonicas`
3. `Riesgos de acoplamiento futuro`
4. `Acciones de correccion recomendadas`

## Restricciones
- No permitir imports de `pygame`, `sqlite3` o similares en dominio/aplicacion.
- No proponer fixes que rompan DIP o mezclen responsabilidades entre capas.

