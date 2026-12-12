# Modelo de despliegue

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
> **Documento:** 4.7 Modelo de despliegue  
> **Historial de revisiones**
>
> 🟩 **I2 · Israel Arguello** (aportación 2 de 4): Estilo arquitectónico y modelo de despliegue

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Diagrama de despliegue en estilo C4: nodos de despliegue con los contenedores que corren en cada uno.

- **PC del dueño (lo que se usa en la demo).** Windows 11 sin Docker. Los servicios corren como procesos de Python en `127.0.0.1` y la consola en `localhost:3000`. Memory usa adaptadores en memoria, así que no hace falta Postgres. Telegram solo arranca si hay token.
- **Servidor Ubuntu (despliegue objetivo).** `infra/docker-compose.yml` levanta todo en la red `mindos-net`. Solo Traefik publica puertos (80 y 443); PostgreSQL, Redis y los adjuntos guardan sus datos en volúmenes. Ollama corre en el anfitrión. Este despliegue está escrito pero falta probarlo en un servidor real (HU-38 a HU-40, «En revisión»).

![Diagrama de despliegue](diagramas/d-despliegue.png)

## Referencias

- Bruegge, B. y Dutoit, A. H. *Object-Oriented Software Engineering: Using UML, Patterns, and Java*. Capítulo 6 (descomposición en subsistemas) y capítulo 7 (asignación de subsistemas a procesadores y componentes, el modelo de hardware y software). [[PENDIENTE: edición, año y páginas del PDF del curso]]
- Brown, S. *The C4 model*. Diagrama de despliegue. <https://c4model.com/>.
- Diagramas: [diagrama «Despliegue»](/diagrams?d=despliegue). Página de plan: [/produccion](/produccion).
- Archivos del repositorio: `scripts/dev_stack.py`, `scripts/demo_escom.py`, `docs/demo/guia-demo.md`, `infra/docker-compose.yml`, `memory/Dockerfile`, `agents/Dockerfile`, `gateway/Dockerfile`, `comms/Dockerfile`, `whatsapp/Dockerfile`, `mcp_server/Dockerfile`, `memory/src/main.py`, `agents/src/config.py`, `agents/src/main.py`, `gateway/src/config.py`, `telegram/src/main.py`, `telegram/src/infrastructure/adapters/telegram_bot_api.py`, `dashboard/package.json`, `dashboard/src/content/produccion.ts`, `dashboard/src/app/produccion/page.tsx`, `plan/README.md`, `plan/06-produccion-despliegue.md`, `plan/07-runway-a-produccion.md`, `.github/workflows/ci.yml`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
