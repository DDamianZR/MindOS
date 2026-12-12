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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 3.1 Modelo de ambiente  
> **Historial de revisiones**
>
> 🟩 **I1 · Israel Arguello** (aportación 1 de 4): Modelo de ambiente y modelo de contexto

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Usamos el *System Landscape* de C4. MindOS aparece como una sola caja junto a las personas y sistemas con los que convive; sus partes internas (PostgreSQL, Redis, Traefik) se ven en el diagrama de contenedores (4.6) y en el despliegue (4.7).

![Modelo de ambiente (C4, System Landscape)](diagramas/d-ambiente.png)

El recuadro punteado es la PC del dueño: ahí corren MindOS y Ollama. Todo lo gris está fuera de nuestro control. GitHub Actions solo prueba y construye el código; no instala nada en la PC.

## Referencias

- Brown, S. *The C4 model for visualising software architecture*. System Landscape Diagram (nivel por encima del contexto de un solo sistema) y System Context. <https://c4model.com/>. [[PENDIENTE: la ficha bibliográfica exacta que pide el PDF del curso]]
- Contexto ya publicado: [diagrama «Contexto C4»](/diagrams?d=contexto).
- Archivos del repositorio: `plan/README.md`, `plan/08-asistente-personal-claude.md`, `gateway/src/config.py`, `gateway/src/main.py`, `agents/src/config.py`, `agents/src/main.py`, `memory/src/config.py`, `telegram/src/main.py`, `telegram/src/infrastructure/adapters/telegram_bot_api.py`, `telegram/src/infrastructure/adapters/gateway_assistant.py`, `whatsapp/src/comms_client.js`, `mcp_server/mindos_mcp/server.py`, `mcp_server/mindos_mcp/tools.py`, `infra/docker-compose.yml`, `.github/workflows/ci.yml`, `docs/demo/guia-demo.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
