# Skill: revision-persistencia

## Cuando usar esta skill
Usar cuando los cambios tocan persistencia, datos o flujo de guardado/carga y hay que validar contrato y seguridad de la capa SQLite.

## Fuentes obligatorias
- `AGENTS.md`
- `ARCHITECTURE.md`
- `DATABASE.md`
- `src/application/ports/persistence_port.py`
- Adapters de persistencia modificados
- Tests de integracion relacionados

## Pasos
1. Verificar que aplicacion accede a persistencia solo via `PersistencePort`.
2. Revisar operaciones de repositorio: firmas, comportamiento y compatibilidad con contratos.
3. Validar SQL, transacciones, manejo de errores tecnicos y formato de tiempos (ISO 8601 UTC).
4. Confirmar migraciones/versionado al cambiar esquema; si falta, marcar gap tecnico.
5. Reportar riesgos de integridad de datos y acciones de mitigacion.

## Formato de salida
1. `Contrato y uso de persistencia`
2. `Revision tecnica del adapter SQLite`
3. `Riesgos de datos y migraciones`
4. `Tests de persistencia faltantes`
5. `Checklist antes de aprobar`

## Restricciones
- No permitir SQL en dominio ni casos de uso.
- No aceptar cambios de schema sin estrategia de migracion/versionado.

