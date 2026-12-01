# Modelo de ambiente

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Israel |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

El modelo de ambiente es el System Landscape de C4: MindOS como una sola caja, y las personas y los sistemas con los que convive. No abre los servicios internos. Ese corte ya existe como contexto en [/diagrams?d=3.1](/diagrams?d=3.1) y en `docs/c4/` (vista `index` de `docs/c4/views.c4`, modelo en `docs/c4/mindos.c4`). El contexto publicado no dibuja Telegram, la API de Claude, GitHub Actions ni el navegador. Esta sección los agrega porque el código y los flujos de CI sí los usan, y marca qué falta decidir para que el paisaje y el modelo LikeC4 no se contradigan.

### 1. La persona

El modelo C4 declara un solo actor, `owner`: el dueño de MindOS, mono-usuario. Captura conocimiento, consulta y explora el grafo (`docs/c4/mindos.c4`). La decisión de autenticación es la misma: API key para servicios y JWT para la persona; multi-usuario queda como futuro (`plan/README.md`, fila Auth).

En la consola esa persona entra por el navegador. En el arranque de presentación, `scripts/dev_stack.py` imprime el usuario de desarrollo `admin`. El canal de Telegram solo reenvía al asistente a los identificadores listados en `TELEGRAM_ALLOWED_USER_IDS` (`docs/demo/guia-demo.md`).

[[PENDIENTE: nombre con el que el equipo presenta al dueño del sistema. El modelo dice «dueño», mono-usuario; no pongas a los cuatro integrantes como usuarios del producto si el sistema no los distingue.]]

[[PENDIENTE: ¿el paisaje debe incluir al equipo de desarrollo como segunda persona, la que empuja el repositorio y dispara GitHub Actions? El modelo C4 actual no la tiene.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 2. Sistemas con los que convive

| Sistema | Relación con MindOS | Qué hace el código | Dónde se ve |
|---|---|---|---|
| Navegador del usuario | La persona abre la consola. La consola llama al Gateway con JSON y, en el chat, con `text/event-stream`. | `DASHBOARD_URL` por defecto `http://localhost:3000` (`gateway/src/config.py`). El Gateway lista ese origen para CORS. | `dashboard/`, `gateway/src/config.py`, `gateway/src/main.py` |
| WhatsApp | La persona envía notas, fotos, audios y documentos. El adaptador los normaliza y los entrega a Comms. | Node.js y Baileys. `whatsapp/src/comms_client.js` hace `POST /api/v1/comms/inbound`. Comms devuelve la respuesta con `POST /send` al adaptador. En el compose el adaptador escucha 8004 solo dentro de `mindos-net`. | `whatsapp/src/`, `comms/src/infrastructure/adapters/whatsapp_outbound_adapter.py`, [/diagrams?d=3.1](/diagrams?d=3.1) |
| Telegram | La persona escribe al bot. MindOS pregunta a la API de Telegram por mensajes nuevos. | Long polling con `getUpdates` (`telegram/src/infrastructure/adapters/telegram_bot_api.py`). No publica un puerto: el canal sale hacia Telegram y entra al asistente por el Gateway (`telegram/src/infrastructure/adapters/gateway_assistant.py`). | `telegram/src/main.py`, `docs/demo/guia-demo.md` |
| API de Claude | MindOS pide el turno del asistente y, si el proveedor efectivo es Anthropic, el razonamiento del grafo. | Modelo por defecto `claude-sonnet-5-5` (`agents/src/config.py`, `ANTHROPIC_MODEL`). Sin credencial, el asistente es `DemoPersonalAgent` y el grafo no llama a Claude (`agents/src/main.py`). | `agents/src/infrastructure/adapters/claude_personal_agent.py`, `agents/src/infrastructure/adapters/anthropic_llm.py` |
| Ollama | MindOS pide embeddings y, en el camino local, el modelo de razonamiento. | Por defecto `nomic-embed-text`, 768 dimensiones (`memory/src/config.py`, `EMBEDDING_DIM`). El plan fija `qwen3:8b` para el servidor (`plan/README.md`, sección 2). URL de compose: `http://host.docker.internal:11434`. Ollama no va dentro del compose. | `memory/src/infrastructure/adapters/ollama_embedding.py`, `infra/docker-compose.yml` |
| Asistentes MCP | Un cliente MCP (el modelo C4 nombra Claude Desktop y Claude Code) busca, captura y explica usando MindOS como memoria de largo plazo. | El servidor expone `mindos_search`, `mindos_ingest`, `mindos_context`, `mindos_ask_cognitive` y `mindos_explain` (`mcp_server/mindos_mcp/server.py`). El cliente HTTP del servidor habla con el Gateway, no con Memory directo (`mcp_server/mindos_mcp/server.py`, `GATEWAY_URL`). | `docs/c4/mindos.c4`, `mcp_server/mindos_mcp/tools.py` |
| GitHub Actions | Construye y prueba el repositorio. No instala el sistema en el servidor. | El flujo `CI` (`.github/workflows/ci.yml`) corre en push a `main` o `master` y en pull requests: Ruff y pytest en Python 3.12, pruebas de WhatsApp en Node 20, tipos, ESLint y build de la consola en Node 24, y build de imágenes con etiqueta de CI más la validación del compose. El flujo `C4 Pages` publica el modelo cuando cambia `docs/c4`. | [/diagrams?d=6.4](/diagrams?d=6.4), `docs/c4/README.md` |
| GitHub Pages | Publica el modelo C4 para consultarlo, no para operar la memoria. | `docs/c4/README.md` enlaza `https://ddamianzr.github.io/MindOS/`. El deploy lo hace `actions/deploy-pages` en `.github/workflows/c4-pages.yml`. | `docs/c4/README.md` |

El contexto [/diagrams?d=3.1](/diagrams?d=3.1) ya muestra al usuario, MindOS, WhatsApp, la API de Claude, Ollama y los asistentes MCP. El modelo LikeC4 de `docs/c4/mindos.c4` todavía describe a Ollama como el sitio del razonamiento y no dibuja la API de Claude ni Telegram. La Fase 7 movió el asistente a Claude y dejó Ollama para embeddings y como alternativa local (`plan/README.md`, fila LLM; `plan/08-asistente-personal-claude.md`).

[[PENDIENTE: actualizar `docs/c4/mindos.c4` para que el paisaje de este artefacto y el modelo publicado digan lo mismo, o declarar en la entrega que el LikeC4 es el objetivo anterior a la Fase 7. Decide cuál de los dos manda.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 3. System Landscape

MindOS queda como una caja. Los servicios, Traefik y las bases no aparecen: eso es el nivel de contenedores ([/diagrams?d=3.2](/diagrams?d=3.2)), no el ambiente.

```mermaid
C4Context
title System Landscape de MindOS
Person(usuario, "Usuario", "Dueño, mono-usuario. Captura y consulta su memoria.")
System(mindos, "MindOS", "Versiona el conocimiento, explica el razonamiento y conversa con el asistente.")
System_Ext(navegador, "Navegador", "Abre la consola Next.js y llama al Gateway.")
System_Ext(whatsapp, "WhatsApp", "Notas, fotos, audios y documentos.")
System_Ext(telegram, "Telegram", "Bot API. MindOS lee con long polling.")
System_Ext(claude, "API de Claude", "Asistente y razonamiento. Modelo claude-sonnet-5-5.")
System_Ext(ollama, "Ollama", "Embeddings nomic-embed-text y modelo local.")
System_Ext(asistentes, "Asistentes MCP", "Clientes que usan MindOS como memoria de largo plazo.")
System_Ext(actions, "GitHub Actions", "Pruebas y build. No despliega al servidor.")
System_Ext(pages, "GitHub Pages", "Sitio del modelo C4.")
Rel(usuario, navegador, "Abre la consola")
Rel(navegador, mindos, "Captura y consulta", "JSON y SSE")
Rel(usuario, whatsapp, "Envía notas y archivos")
Rel(whatsapp, mindos, "Entrega mensajes", "Baileys")
Rel(usuario, telegram, "Escribe al bot")
Rel(mindos, telegram, "Pide mensajes nuevos", "getUpdates")
Rel(asistentes, mindos, "Busca, captura y explica", "MCP")
Rel(mindos, claude, "Pide respuestas", "HTTPS")
Rel(mindos, ollama, "Pide embeddings y modelo local", "HTTP")
Rel(actions, mindos, "Construye y prueba el repositorio")
Rel(actions, pages, "Publica el modelo C4")
Rel(usuario, pages, "Consulta los diagramas")
```

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 4. Qué queda fuera de esta caja a propósito

- PostgreSQL, Redis, Traefik y el disco de adjuntos son contenedores de MindOS, no sistemas vecinos. Están en `docs/c4/mindos.c4` en el nivel 2 y en [/diagrams?d=3.2](/diagrams?d=3.2).
- Tesseract y faster-whisper corren dentro de Memory cuando el proveedor es `tesseract` o `faster_whisper` (`memory/src/main.py`). No son sistemas externos del paisaje.
- MinIO sigue implementado (`memory/src/infrastructure/adapters/minio_storage.py`) y el compose de hoy usa el disco local (`STORAGE_TYPE: local_fs` en `infra/docker-compose.yml`). La página [/produccion](/produccion) lo dibuja en el plan, no en el arranque actual.
- La estación con modelos grandes (`qwen3-coder:30b`, `qwen2.5-coder:14b`) está en el plan (`plan/README.md`, sección 2). El diagrama [/diagrams?d=6.1](/diagrams?d=6.1) dice que ningún servicio lee esa dirección, así que no entra al paisaje como sistema ya conectado.

[[PENDIENTE: ¿el curso pide el paisaje solo de lo que corre hoy, o también de lo que el plan todavía no conecta (MinIO, modelos de la estación, servidor Ubuntu)? Escribe el criterio en una frase.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

## Referencias

- Brown, S. *The C4 model for visualising software architecture*. System Landscape Diagram (nivel por encima del contexto de un solo sistema) y System Context. <https://c4model.com/>. [[PENDIENTE: la ficha bibliográfica exacta que pide el PDF del curso]]
- Contexto ya publicado: [/diagrams?d=3.1](/diagrams?d=3.1). Modelo y vistas: `docs/c4/README.md`, `docs/c4/mindos.c4`, `docs/c4/views.c4`. Sitio: <https://ddamianzr.github.io/MindOS/>.
- Archivos del repositorio: `plan/README.md`, `plan/08-asistente-personal-claude.md`, `gateway/src/config.py`, `gateway/src/main.py`, `agents/src/config.py`, `agents/src/main.py`, `memory/src/config.py`, `telegram/src/main.py`, `telegram/src/infrastructure/adapters/telegram_bot_api.py`, `telegram/src/infrastructure/adapters/gateway_assistant.py`, `whatsapp/src/comms_client.js`, `mcp_server/mindos_mcp/server.py`, `mcp_server/mindos_mcp/tools.py`, `infra/docker-compose.yml`, `.github/workflows/ci.yml`, `.github/workflows/c4-pages.yml`, `docs/demo/guia-demo.md`, `dashboard/src/content/diagrams/arquitectura.ts`, `dashboard/src/content/diagrams/infraestructura.ts`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
