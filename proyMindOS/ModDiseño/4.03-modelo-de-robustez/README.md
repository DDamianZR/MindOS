# Modelo de robustez

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Diego |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 4.3 Modelo de robustez  
> **Historial de revisiones**
>
> 🟧 **D3 · Diego Canales** (aportación 3 de 4): Modelo de objetos y modelo de robustez

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

## Contenido

Análisis de robustez de CU-01 según Rosenberg y Stephens: interfaces (lo que toca el actor), controles (la lógica) y entidades (lo que se guarda). Respetamos la regla de que los actores solo hablan con interfaces y las entidades solo con controles.

Lo importante del diagrama es que la pantalla y el puente de WhatsApp llegan al mismo control, «Recibir la captura», y que «Procesar la captura» ya no necesita al actor. Eso es justo lo que hace el código: Comms recibe y Memory procesa, con el evento `message.received` en medio. «Recibir la captura» es la ruta `/comms/inbound` de Comms; los otros controles son métodos de `IngestionPipelineService` (`handle_event`, `_resolve_content`, `_ingest`, `_auto_link`) y las entidades son las clases del dominio (3.5).

![Diagrama de robustez de CU-01](diagramas/d-robustez-capturar.png)

## Referencias

- Rosenberg, Doug y Stephens, Matt. *Use Case Driven Object Modeling with UML: Theory and Practice*. Apress. Capítulo de robustness analysis (reglas actor–frontera–control–entidad).
- Sun Microsystems. *Object-Oriented Analysis and Design Using UML*, Module 10: Robustness Analysis. [[PENDIENTE: completa la ficha bibliográfica con la edición que usa el PDF del curso]]
- Diagramas ya publicados: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general), [diagrama «Secuencia del Gateway»](/diagrams?d=secuencia-capturar), [diagrama «Comunicación de un turno»](/diagrams?d=secuencia-capturar).
- Archivos del repositorio en los que se basa: `memory/src/application/services/ingestion_pipeline.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/services/context_builder.py`, `mcp_server/mindos_mcp/mindos_client.py`, `agents/src/api/assistant_router.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/api/approvals_router.py`, `agents/src/domain/executor/capability_executor.py`, `gateway/src/main.py`, `telegram/src/application/services/conversation_service.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
