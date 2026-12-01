# Definición de actores

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Requerimientos |
| Responsable | Aldo |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Un actor primario persigue un objetivo e inicia el caso de uso. Uno secundario colabora para que ese caso se complete. El diagrama general ya dibujado cubre al dueño, al cliente MCP, a WhatsApp y a Ollama: [`/diagrams?d=1.1`](/diagrams?d=1.1) (fuentes `docs/uml/src/comportamiento/casos-de-uso-captura.puml` y `docs/uml/src/comportamiento/casos-de-uso-consulta.puml`). Telegram, la API de Claude y el planificador de rutinas no están en ese dibujo; salen del código y se resumen al final de esta sección.

Los nombres de caso de uso de la tabla respetan los del diagrama. Donde el código añade un caso que el diagrama no nombra, se indica.

### Tabla de actores

| Actor | Tipo | Descripción | Objetivos | Casos de uso |
|---|---|---|---|---|
| Usuario (Dueño de MindOS) | Humano, primario | Única persona del sistema. Entra con usuario y contraseña; el Gateway emite un JWT HS256 de 1440 minutos (`gateway/src/config.py`, `gateway/src/main.py`). También captura por WhatsApp, por Telegram y por la CLI. | Conservar lo que piensa, recuperarlo, entender cómo se llegó a una conclusión y decidir qué puede hacer el agente. | Iniciar sesión (JWT). Capturar conocimiento (CLI, REST, consola, MCP). Capturar por WhatsApp. Capturar sin conexión (cola de la PWA). Buscar conocimiento. Obtener contexto GraphRAG con citas. Hacer las siete preguntas cognitivas. Explicar cómo se llegó a un nodo. Explorar grafo, historial y viaje en el tiempo. Revisar contradicciones. Plantear una meta al agente. Resolver aprobación. Registrar decisión. Archivar o restaurar un nodo. Activar, pausar o archivar una rutina, y crear una rutina que nace activa (`agents/src/api/routines_router.py`). Conversar con el asistente. |
| Asistentes externos por MCP | Sistema, primario | Claude Desktop, Claude Code u otro cliente MCP. Hablan con MindOS por el Gateway, con clave de API (`mcp_server/README.md`). Herramientas: `mindos_search`, `mindos_ingest`, `mindos_context`, `mindos_ask_cognitive`, `mindos_explain`. | Usar la memoria de MindOS como memoria de largo plazo sin pasar por la consola. | Capturar conocimiento. Buscar conocimiento. Obtener contexto GraphRAG. Hacer las siete preguntas cognitivas (salvo «cómo llegué a esto», que va por `mindos_explain`). Explicar un nodo. No resuelven aprobaciones ni crean o activan rutinas: la clave de servicio recibe 403 (`gateway/src/main.py`). |
| WhatsApp | Sistema, secundario | Canal externo. El puente Node con Baileys traduce el mensaje (texto, imagen, audio o documento) a una captura y puede devolver la respuesta (`whatsapp/src/index.js`, `plan/03-gateway-comunicacion.md`). | Entregar al dueño la captura y, si aplica, la respuesta o el aviso de una aprobación, por el mismo chat. | Capturar por WhatsApp (extiende la captura). Pedir aprobación de una capacidad sensible cuando la meta trae canal de respuesta. Responder por el canal de origen (`docs/uml/src/comportamiento/casos-de-uso-consulta.puml`). |
| Telegram | Sistema, secundario | Canal externo, posterior al diagrama de casos de uso. Long polling a la Bot API; cada chat autorizado tiene su conversación con el asistente. Solo texto. Comandos `/nueva` y `/ayuda` (`telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`). | Llevar el texto del dueño al asistente, a través del Gateway, y devolver la respuesta. | Conversar con el asistente. Pedirle que guarde algo o que investigue en la web. No está dibujado en [`/diagrams?d=1.1`](/diagrams?d=1.1). |
| Planificador de rutinas | Sistema, primario | Bucle interno del servicio de agentes. Si `ROUTINES_ENABLED` es verdadero, arranca con el proceso y revisa cada `ROUTINES_TICK_SECONDS` (30 por defecto). Solo toma rutinas en estado `active` cuya hora ya llegó (`agents/src/main.py`, `agents/src/infrastructure/adapters/pg_routine_store.py`). | Ejecutar el prompt de la rutina como un turno del asistente y guardar el resultado. | Ejecutar una rutina vencida. No dispara las que están en `pending_activation`, `paused` o `archived`. Un fallo de una ejecución no pausa la rutina: anota el error y calcula la siguiente hora (`agents/src/application/assistant/routines.py`). |
| API de Claude | Sistema, secundario | API de Anthropic. Modelo por defecto `claude-sonnet-5-5`. Sirve al asistente (herramientas, streaming, búsqueda web) y, si hay credencial y el proveedor efectivo es Anthropic, al planner y al reviewer (`agents/src/config.py`, `agents/src/main.py`). | Completar el turno: texto, herramientas y, si están activas, `web_search` y `web_fetch`. | Conversar con el asistente. Ejecutar el turno de una rutina. Investigar en la web. Plantear una meta, cuando el grafo de agentes usa este proveedor. Sin clave, el chat usa el asistente de demostración y no llama a esta API. |
| Ollama | Sistema, secundario | Servicio local de modelos. Embeddings `nomic-embed-text`, 768 dimensiones. También es el proveedor por defecto del LLM que confirma contradicciones (`qwen3:8b` en `memory/src/config.py`). El plan lo mantiene como alternativa local del grafo de agentes con `LLM_PROVIDER=ollama`. | Calcular vectores y, cuando le toca, juzgar si dos afirmaciones se contradicen. | Deduplicar semánticamente. Auto-enlazar. Detectar contradicciones. Buscar conocimiento. Obtener contexto GraphRAG. Los cuatro primeros están asociados a Ollama en el diagrama de captura y de consulta. |

La consola web, la CLI y REST no son actores aparte: son canales con los que el dueño inicia la captura. El diagrama los deja dentro del caso «Capturar conocimiento».

### Actores que el diagrama 1.1 no dibuja

```mermaid
flowchart LR
  dueno["Usuario"]
  telegram["Telegram"]
  planificador["Planificador de rutinas"]
  claude["API de Claude"]
  dueno -->|texto| telegram
  telegram -->|turno del asistente| claude
  planificador -->|rutina active y vencida| claude
```

[[PENDIENTE: ¿el planificador es primario o secundario? Aquí es primario porque nadie pulsa «ejecutar» cuando llega la hora. Si en tu lectura el objetivo sigue siendo del dueño, pásalo a secundario y dilo en la defensa.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? El diagrama junta CLI, REST, consola y MCP en un solo caso de uso, y deja Telegram fuera. ¿Separarías Telegram como extensión de la captura, igual que WhatsApp, o lo dejarías solo como canal del asistente?]]

## Referencias

- Materiales Kickoff PMI (definición de actores y de casos de uso).
- Archivos del repositorio en los que se basa: `docs/uml/src/comportamiento/casos-de-uso-captura.puml`, `docs/uml/src/comportamiento/casos-de-uso-consulta.puml`, `docs/c4/mindos.c4`, `gateway/src/main.py`, `gateway/src/config.py`, `mcp_server/README.md`, `mcp_server/mindos_mcp/server.py`, `whatsapp/src/index.js`, `plan/03-gateway-comunicacion.md`, `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/api/routines_router.py`, `agents/src/application/assistant/routines.py`, `agents/src/infrastructure/adapters/pg_routine_store.py`, `memory/src/config.py`.
- Diagrama existente: [`/diagrams?d=1.1`](/diagrams?d=1.1). La autenticación y el límite de peticiones están en [`/diagrams?d=7.4`](/diagrams?d=7.4). Los permisos de la clave de servicio están en [`/diagrams?d=7.7`](/diagrams?d=7.7).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
