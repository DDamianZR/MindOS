# Definición de stakeholders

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
> **Documento:** 2.2 Stakeholders  
> **Historial de revisiones**
>
> 🟦 **A1 · Aldo Zamora** (aportación 1 de 4): Visión, stakeholders y actores

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Aldo Zamora (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Aldo Zamora (con IA) |

## Contenido

Seguimos el registro de interesados del cursillo *Kickoff* del PMI.

<!-- word-table: caption=Registro de stakeholders; widths=3.4,4.2,1.6,2.0,5.2 -->
| Stakeholder | Rol | Interés | Influencia | Qué espera |
|---|---|---|---|---|
| Dueño de la memoria | Usuario único del sistema. | Alto | Alto | No perder lo capturado, encontrarlo rápido y que el asistente no actúe solo en lo sensible. |
| Profesora Reyna Elia Melara Abarca | Define los artefactos y evalúa. | Alto | Alto | Artefactos con el formato pedido, un producto que funcione en el video y el uso de IA declarado. |
| Equipo (Aldo, Diego, Israel, Jennifer) | Requerimientos, programación, servidores y UX/UI. | Alto | Alto | Requerimientos rastreables hasta el código y las pruebas; que la demo arranque igual que en desarrollo. |
| ESCOM, IPN | Institución. | Medio | Medio | Un proyecto de análisis y diseño sobre un sistema real. |
| Anthropic | Proveedor de la API de Claude. | Bajo | Alto | Que se respeten sus condiciones de uso. Sin su API el asistente queda en modo demo. |
| WhatsApp y Telegram | Canales externos. | Bajo | Medio | Ninguna; si un canal falla, solo ese canal deja de funcionar. |
| Clientes MCP | Otros asistentes que usan MindOS como memoria. | Medio | Medio | Herramientas estables para buscar y guardar. |

Con esto, al dueño, a la profesora y al equipo los atendemos de cerca; a Anthropic hay que tenerlo en cuenta porque sin su servicio el asistente no funciona completo; los canales solo se monitorean.

## Referencias

- Materiales Kickoff PMI (registro de stakeholders: rol, interés, influencia, expectativas y estrategia de comunicación).
- Archivos del repositorio en los que se basa: `docs/equipo/estado-de-los-entregables.md`, `plan/README.md`, `plan/03-gateway-comunicacion.md`, `plan/08-asistente-personal-claude.md`, `plan/09-agente-y-consola.md`, `gateway/src/main.py`, `gateway/src/config.py`, `agents/src/config.py`, `whatsapp/src/index.js`, `telegram/src/main.py`, `mcp_server/README.md`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
