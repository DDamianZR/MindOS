# Mapa de características

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Análisis |
| Responsable | Aldo |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

> **Eq Zero Tokens · MindOS**  
> **Documento:** Mapa de características (va dentro de 3.3)  
> **Historial de revisiones**
>
> 🟦 **A3 · Aldo Zamora** (aportación 3 de 4): Backlog, características de alto nivel y algoritmos

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 03/12/2026 | 0.2 | Contenido completo y diagramas. | Aldo Zamora (con IA) |
| 08/12/2026 | 0.3 | Carátula y carpeta propia del artefacto. | Aldo Zamora (con IA) |

## Contenido

El mapa tiene tres niveles bajo el producto: capacidad, característica y subcaracterística. No sustituye al diagrama de casos de uso. Ese diagrama ya está en la consola, con la captura y la consulta: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general).

Los casos de uso de ese diagrama (capturar, deduplicar, registrar procedencia, auto-enlazar, contradicciones, búsqueda, contexto, siete preguntas, explicar, metas, aprobaciones, archivar) corresponden a las ramas Captura, Memoria y Razonamiento. Telegram, la API de Claude y el planificador de rutinas no están dibujados ahí; aparecen en este mapa porque el código los tiene (`telegram/src/main.py`, `agents/src/config.py`, `agents/src/main.py`).

![Mapa de características de MindOS](diagramas/b-mapa-de-caracteristicas-1.png)

### Qué representa cada rama

| Capacidad | Qué cubre | Dónde está |
|---|---|---|
| Captura | Entra texto por la consola, la CLI, REST, WhatsApp, Telegram o MCP. Imagen, PDF y audio pasan por OCR o transcripción en el pipeline de comunicaciones. Una captura nueva, si se parece lo suficiente a un nodo activo, no queda suelta. | `plan/03-gateway-comunicacion.md`, `whatsapp/src/index.js`, `telegram/src/application/services/conversation_service.py`, `mcp_server/mindos_mcp/server.py`, `memory/src/config.py` |
| Memoria | El objeto se versiona, se puede archivar sin borrarlo y se puede ver como estaba en una fecha. Las relaciones tienen tipo y, al cerrarse, una vigencia. El contexto cita nodos. | `memory/src/main.py`, `schemas/mindos_schemas/domain/object_type.py`, `schemas/mindos_schemas/domain/relation_type.py`, `memory/src/infrastructure/database/repositories.py` |
| Razonamiento | Cada corrida del agente puede dejar episodio. `/explain` reconstruye la cadena. El grafo corta a los tres reintentos. La contradicción automática solo compara `fact` y `hypothesis`. La decisión no se fusiona por parecido. Los patrones de hoy son conteos por mes y tipo. | `agents/src/domain/planner/agent_graph.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/api/cognitive_router.py`, `memory/src/application/services/cognitive_queries.py` |
| Agente | El asistente usa la memoria, puede investigar en la web y, sin la API de Claude, queda en demostración. Las rutinas que él propone nacen pendientes; las que crea la persona por la API nacen activas. El planificador mira cada 30 segundos. Lo sensible no corre hasta la aprobación, y esa resolución exige JWT. | `agents/src/application/assistant/toolbox.py`, `agents/src/api/routines_router.py`, `agents/src/main.py`, `agents/src/config.py`, `gateway/src/main.py` |
| Acceso | El Gateway es el ingreso autenticado, con el cupo de 120 peticiones por 60 segundos y por IP, y propaga `X-Correlation-Id`. La consola muestra grafo, tiempo, asistente, rutinas y estadísticas. | `gateway/src/main.py`, `gateway/src/config.py`, `plan/04-interfaces.md`, `plan/09-agente-y-consola.md` |

### Lo que el mapa no incluye, porque no está construido

Consolidación nocturna, digest de ideas dormidas, investigación que escribe un episodio, promoción automática de hipótesis a hecho, conectores de calendario o correo, canal de correo y el cierre de producción (respaldos probados, observabilidad, CI remoto). Están en `plan/05-automatizacion.md`, `plan/09-agente-y-consola.md` (F8-T9) y `plan/README.md` §5.

[[PENDIENTE: ¿qué cambiarías de esta decisión? El mapa mezcla lo que el dueño ve (consola, WhatsApp) con lo que solo opera el sistema (planificador, correlation id). ¿Sacarías el nivel de infraestructura de un mapa de características de producto y lo dejarías en el modelo C4?]]

[[PENDIENTE: ¿la rama de patrones debe quedarse, siendo un conteo, o la bajas hasta que exista el agente de la fase 5?]]

## Referencias

- El mapa de características de alto nivel es el artefacto que el curso pide junto al diagrama general de casos de uso.
- Archivos del repositorio en los que se basa: `plan/03-gateway-comunicacion.md`, `plan/04-interfaces.md`, `plan/05-automatizacion.md`, `plan/09-agente-y-consola.md`, `plan/README.md`, `whatsapp/src/index.js`, `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`, `mcp_server/mindos_mcp/server.py`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/api/cognitive_router.py`, `memory/src/application/services/contradiction_detector.py`, `memory/src/application/services/cognitive_queries.py`, `memory/src/infrastructure/database/repositories.py`, `schemas/mindos_schemas/domain/object_type.py`, `schemas/mindos_schemas/domain/relation_type.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/api/routines_router.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/domain/planner/agent_graph.py`, `gateway/src/main.py`, `gateway/src/config.py`.
- Diagrama existente: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
