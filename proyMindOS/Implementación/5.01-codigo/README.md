# Clases de software y nivel de código

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Diego |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** 4.5 Clases de software  
> **Historial de revisiones**
>
> 🟧 **D4 · Diego Canales** (aportación 4 de 4): Clases de software

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Diego Canales (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Diego Canales (con IA) |

## Contenido

Es el nivel 4 de C4: un zoom al componente IngestionPipelineService y a la ruta de ingesta del contenedor Memory (figura de componentes, 4.6). Elegimos esta parte porque es la más usada (todo lo que entra pasa por aquí) y la que mejor muestra los puertos. Las clases y firmas son las del código (`memory/src`).

![Clases de software de la captura (C4, nivel 4)](diagramas/d-clases-captura.png)

La ruta `ingest_knowledge` solo conoce interfaces: `EmbeddingPort`, `VectorStorePort` y `DatabasePort`. En la demo esas interfaces las implementan adaptadores en memoria; en el servidor, `OllamaEmbedding` y los repositorios de Postgres. Las pruebas usan los adaptadores en memoria, por eso corren sin base de datos.

## Referencias

- Brown, Simon. *The C4 model for visualising software architecture*. Nivel de código. https://c4model.com/diagrams/code
- Diagramas ya publicados: [diagrama «Modelo de dominio»](/diagrams?d=clases-captura), [diagrama «Flujo del turno del asistente»](/diagrams?d=algoritmo-turno).
- Archivos del repositorio en los que se basa: `memory/src/main.py`, `memory/src/config.py`, `schemas/mindos_schemas/api/v1/memory_dto.py`, `memory/src/application/services/context_builder.py`, `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/application/ports/personal_agent.py`, `agents/src/api/assistant_router.py`, `agents/src/domain/planner/agent_graph.py`, `agents/src/config.py`, `plan/NOTAS.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
