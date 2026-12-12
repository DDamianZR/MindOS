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

> **Eq Zero Tokens · MindOS**  
> **Documento:** 4.1 Estilo arquitectónico  
> **Historial de revisiones**
>
> 🟩 **I2 · Israel Arguello** (aportación 2 de 4): Estilo arquitectónico y modelo de despliegue

| Fecha | Versión | Descripción | Autor(es) |
|---|---|---|---|
| 01/12/2026 | 0.1 | Primer borrador generado con IA a partir del código y del plan. | Israel Arguello (con IA) |
| 10/12/2026 | 1.0 | Reescrito con el formato que pide la profesora. | Israel Arguello (con IA) |

## Contenido

Tomamos como referencia los estilos del capítulo 6 de Bruegge y Dutoit. MindOS combina tres:

- **Microservicios (cliente/servidor):** Gateway, Memory, Agents y Comms son procesos separados con su API REST. El Gateway es la única entrada.
- **Capas cerradas con puertos y adaptadores (hexagonal):** dentro de cada servicio, el dominio y la aplicación no importan nada de infraestructura; la base, Ollama o Claude entran por un puerto.
- **Publicar/suscribir:** Comms publica `message.received` en Redis Streams y Memory lo consume con su grupo de consumidores.

![Estilo arquitectónico de MindOS](diagramas/d-estilo-arquitectonico.png)

Por qué así: lo que más cambia son los proveedores. El modelo puede ser Claude, Ollama o uno simulado para pruebas, y la demo usa adaptadores en memoria en lugar de Postgres; con puertos eso es cambiar un adaptador y no tocar el dominio. El bus deja que un mensaje de WhatsApp se acepte aunque Memory esté ocupado. El costo es que hay más procesos que levantar; para la demo hay un script (`scripts/dev_stack.py`) que arranca todo en local.

## Referencias

- Bruegge, B. y Dutoit, A. H. *Object-Oriented Software Engineering: Using UML, Patterns, and Java*. Capítulo 6, «System Design: Decomposing the System»: subsistemas e interfaces, acoplamiento y cohesión, capas abiertas y cerradas, y estilos (repositorio, modelo-vista-controlador, cliente-servidor, par a par, tres capas, cuatro capas, tubería y filtro). [[PENDIENTE: edición, año y páginas que pide el PDF del curso]]
- Diagramas del catálogo: [diagrama «Microservicios»](/diagrams?d=estilo-arquitectonico).
- Archivos del repositorio: `plan/README.md` (reglas 5 y 8, decisiones de arquitectura, sección 3), `plan/NOTAS.md`, `plan/09-agente-y-consola.md`, `common/mindos_common/event_bus.py`, `gateway/src/main.py`, `gateway/src/config.py`, `memory/src/main.py`, `memory/src/application/services/ingestion_pipeline.py`, `comms/src/config.py`, `comms/src/main.py`, `agents/src/main.py`, `infra/docker-compose.yml`, `scripts/dev_stack.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | Claude (Anthropic) en Claude Code. |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. En la versión 1.0, reescribirlo con el formato que pide la profesora. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
