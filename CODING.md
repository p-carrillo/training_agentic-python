# CODING.md

## Objetivo
Definir estandares de desarrollo para mantener un codigo Python limpio, mantenible y alineado con SOLID.

## Version y Herramientas
- Python objetivo: **3.12+**
- Formato: `black`
- Lint: `ruff`
- Tipado: `mypy` (progresivo, estricto en dominio y aplicacion)
- Tests: `pytest`

## Convenciones de Codigo
- Seguir PEP 8 y naming semantico.
- Usar type hints en funciones publicas y casos de uso.
- Funciones pequenas, con una responsabilidad clara.
- Evitar clases "god object" y modulos excesivamente grandes.
- Evitar logica de negocio en handlers de UI/adapters.

## SOLID en el Proyecto

### S - Single Responsibility
Cada modulo/clase debe tener un motivo de cambio principal.

### O - Open/Closed
Extender mediante nuevos adapters o estrategias, sin reescribir el core.

### L - Liskov Substitution
Implementaciones de puertos deben poder sustituirse sin romper casos de uso.

### I - Interface Segregation
Puertos pequenos y especificos (ej. separar render de audio).

### D - Dependency Inversion
Aplicacion y dominio dependen de abstracciones (puertos), no de detalles.

## Reglas de Testing
- Unit tests para dominio y casos de uso (sin framework grafico real).
- Integration tests para adapters (SQLite, render basico, input mapping).
- Cada bug corregido debe agregar al menos un test de regresion.

## Manejo de Errores
- Fallos recuperables: excepciones de aplicacion con mensajes accionables.
- Fallos tecnicos (I/O, DB): capturar en infraestructura y mapear a errores de aplicacion.
- No ocultar excepciones silenciosamente.

## Definicion de Done (DoD)
- Codigo formateado y lint limpio.
- Tests relevantes creados/actualizados y en verde.
- Sin violaciones arquitectonicas (ver `ARCHITECTURE.md`).
- Cambios documentados cuando afectan contratos o puertos.

