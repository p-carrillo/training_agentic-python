# AGENTS.md

## Proposito
Este archivo orquesta los documentos fundacionales del proyecto **Space Invaders en Python**.
Define la fuente de verdad de alto nivel y enlaza los estandares tecnicos para que cualquier agente (humano o IA) pueda contribuir de forma consistente.

## Documentos Core
1. `ARCHITECTURE.md`: define la arquitectura hexagonal del videojuego.
2. `CODING.md`: define estandares de Python, estilo y aplicacion de principios SOLID.
3. `DATABASE.md`: define la capa de persistencia con SQLite y sus reglas de uso.

## Orden de Lectura Obligatorio
1. Leer este archivo (`AGENTS.md`).
2. Leer `ARCHITECTURE.md` para comprender limites, capas y puertos.
3. Leer `CODING.md` para codificar siguiendo convenciones del proyecto.
4. Leer `DATABASE.md` antes de tocar persistencia, progreso o puntuaciones.

## Reglas de Coordinacion
- No introducir dependencias de infraestructura en dominio o aplicacion.
- Toda funcionalidad nueva debe mapearse a un caso de uso (capa aplicacion).
- Toda operacion de persistencia debe pasar por puertos/repositorios definidos.
- Mantener trazabilidad: cada feature debe indicar que parte de arquitectura afecta.

## Objetivo de la Iteracion 0
- Dejar lista la base documental para habilitar desarrollo incremental del juego.
- Establecer contratos estables para UI, logica de juego, y persistencia.
- Reducir deuda tecnica temprana mediante decisiones claras y centralizadas.

## Checklist Antes de Implementar Codigo
- [ ] El cambio respeta arquitectura hexagonal.
- [ ] El cambio cumple convenciones de `CODING.md`.
- [ ] Si hay persistencia, respeta `DATABASE.md`.
- [ ] El cambio es testeable sin acoplarse a detalles de framework/UI.

