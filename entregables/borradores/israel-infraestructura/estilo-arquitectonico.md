# Definición del estilo arquitectónico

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

MindOS no usa un solo nombre de estilo. El sistema que está en el repositorio se descompone en microservicios, cada servicio Python separa el núcleo de la infraestructura con puertos y adaptadores, los servicios se avisan por Redis Streams y el único ingreso autenticado desde fuera es el Gateway. Esta sección describe ese estilo con el código, lo acerca al estilo del capítulo 6 de Bruegge y Dutoit que mejor lo nombra, y señala los diagramas del catálogo que ya lo dibujan.

### 1. El estilo que tiene el sistema

Hay cuatro decisiones ya escritas, no propuestas nuevas.

**Microservicios en un monorepo.** Cada capacidad corre en su proceso, con su puerto de escucha. En el compose de `infra/docker-compose.yml` son Gateway (8000), Memory (8001), Agents (8002), Comms (8003), el adaptador de WhatsApp (8004) y el servidor MCP (8005), más PostgreSQL, Redis y Traefik. El corte y los puertos están dibujados en [/diagrams?d=3.7](/diagrams?d=3.7). El Dashboard (Next.js) no entra en ese compose: lo arranca aparte (`dashboard/package.json`, script `dev`).

**Arquitectura hexagonal dentro de cada servicio Python.** La regla 5 de `plan/README.md` lo fija: `domain/` y `application/` no importan `infrastructure/`. Lo que el núcleo necesita de fuera se declara como un puerto (clase abstracta) y lo implementa un adaptador. `main.py` de cada servicio elige el adaptador al arrancar. Agents es el ejemplo más claro: las capas `api`, `application`, `domain` e `infrastructure` están en [/diagrams?d=3.8](/diagrams?d=3.8) y el mapa puerto–adaptador en [/diagrams?d=3.9](/diagrams?d=3.9). Memory, Gateway, Comms y Telegram siguen el mismo patrón de carpetas `application/ports/` e `infrastructure/adapters/`. WhatsApp está en Node.js (`whatsapp/src/`) y el servidor MCP en `mcp_server/mindos_mcp/`: no tienen esa carpeta de puertos.

**Comunicación por eventos.** `common/mindos_common/event_bus.py` publica en Redis Streams con formato compatible con CloudEvents (campos `specversion`, `id`, `type`, `time`) y grupos de consumo. Hay tres streams, dibujados en [/diagrams?d=3.10](/diagrams?d=3.10):

| Stream | Quién publica | Quién consume | Dónde está el nombre |
|---|---|---|---|
| `mindos.comms` | Comms, al recibir un mensaje (`message.received`) | `IngestionPipelineService`, grupo `memory-ingestion-pipeline`, consumidor `memory-1` | `comms/src/config.py` (`INBOUND_STREAM`); `memory/src/main.py` |
| `mindos.comms.outbound` | Comms, al registrar un envío | Nadie | `comms/src/config.py` (`OUTBOUND_STREAM`); `plan/NOTAS.md` |
| `mindos.memory` | Memory (conocimiento creado, actualizado, archivado, relación, contradicción) | Nadie | `memory/src/main.py` (`MEMORY_STREAM`); `plan/09-agente-y-consola.md` (F8-T14) |

La entrega de una respuesta al canal no espera a ese bus: Agents llama `POST /api/v1/comms/outbound` y Comms publica el evento de salida solo como registro. Lo anota `plan/NOTAS.md`. Si Redis no responde, `publish_event` en `memory/src/main.py` registra el fallo y sigue: el registro durable que el propio código nombra es el `event_log` de la base.

**Gateway como único ingreso.** `gateway/src/main.py` reenvía `/api/v1/{servicio}/...` y no transforma el cuerpo. El mapa está en `gateway/src/config.py` (`SERVICE_ROUTES`): `memory`, `thinking` y `cognitive` van a Memory; `agents` y `approvals` van a Agents; `comms` a Comms; `mcp` al servidor MCP. Antes de reenviar exige API key o JWT, pone `X-Correlation-Id` y cuenta peticiones por IP: 120 en una ventana de 60 segundos (`RATE_LIMIT_REQUESTS`, `RATE_LIMIT_WINDOW_SECONDS`). En el compose, Traefik es el único proceso con puertos hacia el anfitrión (80 y 443) y enruta solo al Gateway. Resolver una aprobación, activar una rutina o crear una rutina exige JWT de sesión humana: una API key de servicio recibe 403 (`_HUMAN_ONLY_ROUTES` en `gateway/src/main.py`).

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 2. El estilo de Bruegge y Dutoit al que más se parece

Bruegge y Dutoit, en el capítulo 6 de *Object-Oriented Software Engineering*, nombran estilos para descomponer el sistema en subsistemas: repositorio, modelo-vista-controlador, cliente-servidor, par a par, tres capas, cuatro capas, y tubería y filtro. En el mismo capítulo describen la arquitectura en capas, abierta o cerrada. El libro no usa las palabras «microservicio» ni «hexagonal». El parecido hay que decirlo con los nombres del capítulo.

El estilo del capítulo 6 que mejor nombra la descomposición de MindOS es **cliente-servidor**. Un servidor ofrece una interfaz; los clientes piden ese servicio y el servidor no queda atado a un cliente concreto. En MindOS la interfaz pública es el Gateway: la consola, el canal de Telegram, el servidor MCP y, en el compose, el adaptador de WhatsApp piden servicios HTTP. Por dentro, el Gateway es cliente de Memory, Agents, Comms y MCP, y cada uno de esos procesos es servidor de su propia API. El corte en servicios con interfaces estables es justo la descomposición en subsistemas que pide el capítulo.

Ese nombre no cubre solo las otras dos decisiones, y conviene decirlo en la entrega:

- El interior de cada servicio Python corresponde a la **arquitectura en capas cerrada** del mismo capítulo. La capa de aplicación depende de un puerto; el adaptador implementa el puerto; el dominio no llama a PostgreSQL, a Ollama ni a la API de Claude. La dependencia apunta hacia dentro. El diagrama [/diagrams?d=3.9](/diagrams?d=3.9) es esa capa cerrada en Agents.
- El tramo de Redis Streams se acerca al estilo **par a par**: quien publica no llama al consumidor. Hoy el parecido es parcial, porque el único grupo suscrito es `memory-ingestion-pipeline` sobre `mindos.comms` ([/diagrams?d=3.10](/diagrams?d=3.10)).
- El pipeline de captura (`IngestionPipelineService` en `memory/src/application/services/ingestion_pipeline.py`) se parece a una **tubería y filtro** local: el mensaje entra, se procesa y sale conocimiento. No es el estilo de todo el sistema: el chat del asistente es una petición síncrona Gateway → Agents → API de Claude, con búsqueda a Memory cuando la herramienta lo pide.
- La consola, los servicios y PostgreSQL también se pueden leer como **tres capas** (presentación, lógica, almacenamiento). Ese corte es más grueso: esconde que Memory, Agents y Comms son servidores distintos y que Agents también escribe sus tablas `agent_*` en la misma base (`agents/src/infrastructure/database/models.py`).

[[PENDIENTE: el equipo defiende en la exposición «cliente-servidor» como estilo principal, o prefiere defender «capas cerradas» o «tres capas». Escribe la justificación con tus palabras y di qué estilo del capítulo 6 descartaste y por qué.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 3. Diagrama del estilo

Los cuatro diagramas del catálogo ya cubren cada faceta. Este dibujo los junta en una sola vista del estilo: clientes, un servidor de ingreso, servicios con núcleo y adaptadores, y el bus.

- Microservicios y puertos: [/diagrams?d=3.7](/diagrams?d=3.7)
- Capas de Agents: [/diagrams?d=3.8](/diagrams?d=3.8)
- Puertos y adaptadores: [/diagrams?d=3.9](/diagrams?d=3.9)
- Eventos: [/diagrams?d=3.10](/diagrams?d=3.10)

```mermaid
flowchart TB
  subgraph clientes ["Clientes del servidor público"]
    navegador["Navegador y consola"]
    telegram["Canal Telegram"]
    mcp["Asistentes vía MCP"]
    whatsapp["WhatsApp, por el adaptador"]
  end
  gateway["Gateway<br/>servidor único: auth, cupo, correlation-id"]
  subgraph servicios ["Microservicios: cada uno, capas cerradas"]
    direction LR
    memory["Memory<br/>núcleo + puertos"]
    agents["Agents<br/>núcleo + puertos"]
    comms["Comms<br/>núcleo + puertos"]
  end
  bus[("Redis Streams<br/>mindos.comms y mindos.memory")]
  subgraph adaptadores ["Adaptadores hacia afuera del núcleo"]
    direction LR
    claude["API de Claude"]
    ollama["Ollama"]
    postgres[("PostgreSQL")]
  end
  navegador --> gateway
  telegram --> gateway
  mcp --> gateway
  whatsapp --> comms
  gateway --> memory
  gateway --> agents
  gateway --> comms
  comms -->|"publica message.received"| bus
  bus -->|"grupo memory-ingestion-pipeline"| memory
  memory -->|"publica; hoy sin suscriptor"| bus
  agents --> memory
  agents --> claude
  memory --> ollama
  memory --> postgres
  agents --> postgres
```

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### 4. Consecuencias que ya se ven en el repositorio

Estas consecuencias salen del código. La valoración —si al equipo le conviene o le estorba— queda para quien reescribe el borrador.

- Un cliente nuevo (la consola, Telegram, un asistente MCP) habla con la misma API del Gateway y no elige el puerto interno del servicio.
- Cambiar el proveedor se hace en el adaptador. Memory elige embeddings con `EMBEDDING_PROVIDER` (`ollama`, `lexical` o mock) en `memory/src/main.py`. Agents, con `LLM_PROVIDER=auto`, usa Claude si hay credencial y, si no, Ollama en producción o un mock en desarrollo (`agents/src/main.py`, `resolve_llm_provider`).
- El bus no es el camino de todas las llamadas. Agents consulta Memory por HTTP (`HttpMemoryGateway`) y avisa a Comms por HTTP. Dos de los tres streams no tienen suscriptor (F8-T14, todavía abierta en `plan/09-agente-y-consola.md`).
- Parte del estado no está detrás de un adaptador durable. Las aprobaciones usan `InMemoryApprovalStore` y el registro de capacidades `InMemoryCapabilityRegistry`. El diagrama [/diagrams?d=6.7](/diagrams?d=6.7) marca que ese estado se pierde con el proceso.
- En la presentación no hay Docker ni Redis: `scripts/dev_stack.py` levanta Memory, Agents, Comms y Gateway en memoria. El estilo se mantiene (los mismos puertos, otros adaptadores: Comms entrega las capturas a Memory por HTTP en lugar del bus) y la persistencia no.

[[PENDIENTE: ventajas y desventajas que vivimos con este estilo]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

## Referencias

- Bruegge, B. y Dutoit, A. H. *Object-Oriented Software Engineering: Using UML, Patterns, and Java*. Capítulo 6, «System Design: Decomposing the System»: subsistemas e interfaces, acoplamiento y cohesión, capas abiertas y cerradas, y estilos (repositorio, modelo-vista-controlador, cliente-servidor, par a par, tres capas, cuatro capas, tubería y filtro). [[PENDIENTE: edición, año y páginas que pide el PDF del curso]]
- Diagramas del catálogo: [/diagrams?d=3.7](/diagrams?d=3.7), [/diagrams?d=3.8](/diagrams?d=3.8), [/diagrams?d=3.9](/diagrams?d=3.9), [/diagrams?d=3.10](/diagrams?d=3.10). Definiciones en `dashboard/src/content/diagrams/arquitectura.ts`.
- Archivos del repositorio: `plan/README.md` (reglas 5 y 8, decisiones de arquitectura, sección 3), `plan/NOTAS.md`, `plan/09-agente-y-consola.md`, `common/mindos_common/event_bus.py`, `gateway/src/main.py`, `gateway/src/config.py`, `memory/src/main.py`, `memory/src/application/services/ingestion_pipeline.py`, `comms/src/config.py`, `comms/src/main.py`, `agents/src/main.py`, `infra/docker-compose.yml`, `scripts/dev_stack.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
