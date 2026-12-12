# Definición de componentes de software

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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 4.6 Contenedores y componentes  
> **Historial de revisiones**
>
> 🟩 **I3 · Israel Arguello** (aportación 3 de 4): Modelo de interacción, contenedores y componentes

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Usamos los niveles 2 y 3 de C4. El de contenedores muestra los procesos que se despliegan por separado; el de componentes abre el contenedor Memory, que es el que tiene más piezas.

![Diagrama de contenedores (C4, nivel 2)](diagramas/d-contenedores.png)

Todos los clientes entran por el Gateway menos el puente de WhatsApp, que habla directo con Comms porque es un proceso de Node.js dentro de la misma red. Agents no toca Redis: le pide a Memory por HTTP lo que necesita.

![Diagrama de componentes de Memory (C4, nivel 3)](diagramas/d-componentes-memory.png "max_h=17")

Los componentes de arriba dependen hacia abajo, hacia los puertos, y los adaptadores implementan esos puertos. Así, cambiar Postgres por los adaptadores en memoria (lo que hace la demo) no toca ni las rutas ni los servicios.

## Referencias

- Bruegge, B. y Dutoit, A. H. *Object-Oriented Software Engineering: Using UML, Patterns, and Java*. Capítulo 6: subsistemas, servicios e interfaces de subsistema, acoplamiento y cohesión. [[PENDIENTE: edición, año y páginas del PDF del curso]]
- Brown, S. *The C4 model*. Nivel 3, diagrama de componentes. <https://c4model.com/>. El único componente C4 del repositorio es Memory: [diagrama «Componentes C4 de Memory»](/diagrams?d=contenedores).
- UML de componentes: [diagrama «Componentes UML»](/diagrams?d=componentes-memory).
- Archivos del repositorio: `plan/README.md`, `memory/src/main.py`, `memory/src/config.py`, `memory/src/application/ports/`, `memory/src/application/services/`, `memory/src/infrastructure/adapters/`, `memory/src/infrastructure/database/repositories.py`, `memory/src/infrastructure/database/thinking_graph_repository.py`, `memory/src/infrastructure/vector/pgvector.py`, `memory/src/api/thinking_router.py`, `memory/src/api/cognitive_router.py`, `memory/src/api/stats_router.py`, `agents/src/main.py`, `agents/src/config.py`, `agents/src/application/ports/`, `agents/src/application/registry/capability_registry_port.py`, `agents/src/domain/`, `agents/src/api/`, `agents/src/infrastructure/adapters/`, `gateway/src/main.py`, `gateway/src/config.py`, `gateway/src/application/ports/rate_limiter.py`, `gateway/src/application/services/security.py`, `comms/src/main.py`, `comms/src/application/ports/communication.py`, `comms/src/infrastructure/adapters/`, `telegram/src/main.py`, `telegram/src/application/ports/`, `telegram/src/infrastructure/adapters/`, `whatsapp/src/`, `mcp_server/mindos_mcp/server.py`, `mcp_server/mindos_mcp/tools.py`, `scripts/dev_stack.py`, `infra/docker-compose.yml`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
