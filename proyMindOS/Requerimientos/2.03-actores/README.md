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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 2.3 Actores  
> **Historial de revisiones**
>
> 🟦 **A1 · Aldo Zamora** (aportación 1 de 4): Visión, stakeholders y actores

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

Un actor es alguien o algo fuera del sistema que interactúa con él. El principal inicia el caso de uso; el secundario le da un servicio.

<!-- word-table: caption=Actores; widths=3.2,2.6,5.4,5.2 -->
| Actor | Tipo | Descripción | Casos de uso |
|---|---|---|---|
| Dueño de MindOS | Persona, principal | Única persona usuaria. Entra con contraseña y usa la consola, WhatsApp, Telegram o la línea de comandos. | Todos los de la figura de la sección 3.3, menos «Ejecutar una rutina». |
| Asistente externo (MCP) | Sistema, principal | Otro asistente, como Claude Desktop, que usa MindOS con una clave de servicio. | CU-01, CU-02 y las siete preguntas. No puede aprobar ni activar rutinas. |
| Planificador de rutinas | Tiempo, principal | Proceso interno que cada 30 segundos revisa qué rutinas activas ya llegaron a su hora. | Ejecutar una rutina. |
| WhatsApp | Sistema, secundario | Entrega los mensajes de texto, imagen, audio o documento del dueño. | CU-01. |
| Telegram | Sistema, secundario | Lleva el texto de un chat autorizado al asistente y devuelve la respuesta. | CU-03. |
| API de Claude | Sistema, secundario | Genera las respuestas del asistente y puede buscar en la web. | CU-03 y CU-05. |
| Ollama | Sistema, secundario | Calcula los embeddings y confirma contradicciones. | CU-01 y CU-02. |

La consola, la línea de comandos y la API REST no son actores: son los medios con los que el dueño llega al sistema.

## Referencias

- Materiales Kickoff PMI (definición de actores y de casos de uso).
- Archivos del repositorio en los que se basa: `gateway/src/main.py`, `gateway/src/config.py`, `mcp_server/README.md`, `mcp_server/mindos_mcp/server.py`, `whatsapp/src/index.js`, `plan/03-gateway-comunicacion.md`, `telegram/src/main.py`, `telegram/src/application/services/conversation_service.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/api/routines_router.py`, `agents/src/application/assistant/routines.py`, `agents/src/infrastructure/adapters/pg_routine_store.py`, `memory/src/config.py`.
- Diagrama existente: [diagrama «Casos de uso»](/diagrams?d=casos-de-uso-general).

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
