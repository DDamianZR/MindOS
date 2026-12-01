# Backlog del producto y tablero de requerimientos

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

Las historias salen de lo que `plan/` marca hecho y de lo que deja abierto. El estado del backlog es **Hecho** o **Pendiente**, según esa fuente. La prioridad MoSCoW es una propuesta de este borrador: Must, lo que el plan trata como núcleo ya construido; Should, canales y poderes del agente ya construidos pero no necesarios para guardar y consultar; Could, lo parcial o posterior; Won't, lo que esta entrega no va a construir. Los puntos de historia no están en el repositorio.

[[PENDIENTE: estima cada historia en puntos, con la escala que use el equipo, y anota el acuerdo. No copies un número de otra materia.]]

[[PENDIENTE: confirma MoSCoW. En particular, si la entrega de la materia promete la demo en el servidor, HU-27 no puede seguir en Won't.]]

### Backlog

#### Épica E1. Fundaciones

El kernel queda persistente, con identificadores ordenables en el tiempo, eventos y un índice vectorial real. Tareas `F0-T1` a `F0-T10` marcadas en `plan/00-fundaciones.md`. La verificación en línea del compose queda en E9.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-01 | Como dueño, quiero que cada objeto tenga un identificador único y ordenable en el tiempo, para reconstruir la línea de lo que capturé. | Must | [[PENDIENTE]] | Hecho |
| HU-02 | Como dueño, quiero que guardar un conocimiento deje un evento durable, para poder seguir qué cambió. | Must | [[PENDIENTE]] | Hecho |

#### Épica E2. Núcleo de conocimiento

Objeto cognitivo, procedencia, consulta por fecha, archivado, deduplicación, relaciones y contexto con citas. `plan/01-knowledge-core.md`, cierre marcado.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-03 | Como dueño, quiero guardar una nota, una idea, un hecho o una hipótesis como objeto con versión, confianza e importancia, para no perder lo que pensé. | Must | [[PENDIENTE]] | Hecho |
| HU-04 | Como dueño, quiero que cada captura pueda guardar de dónde vino, para saber si salió de un chat, un archivo o el propio asistente. | Must | [[PENDIENTE]] | Hecho |
| HU-05 | Como dueño, quiero preguntar cómo estaba mi conocimiento en una fecha, para ver la versión vigente entonces. | Must | [[PENDIENTE]] | Hecho |
| HU-06 | Como dueño, quiero archivar una nota sin borrarla y poder restaurarla, para que deje de salir en las búsquedas sin perder el historial. | Must | [[PENDIENTE]] | Hecho |
| HU-07 | Como dueño, quiero que un reenvío casi idéntico quede enlazado y no como un nodo suelto, para no llenar la memoria de copias. | Must | [[PENDIENTE]] | Hecho |
| HU-08 | Como dueño, quiero relacionar piezas con un tipo (`PART_OF`, `CONTRADICTS`, `EVIDENCES` y el resto del catálogo), para recorrer el grafo con un significado. | Must | [[PENDIENTE]] | Hecho |
| HU-09 | Como dueño, quiero un contexto que cite las notas y sus vecinas, para que una respuesta señale de dónde salió. | Must | [[PENDIENTE]] | Hecho |

#### Épica E3. Razonamiento explicable

Thinking Graph, explicación, siete preguntas, contradicciones y decisiones. `plan/02-thinking-graph.md`, cierre marcado.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-10 | Como dueño, quiero que una corrida del agente deje un episodio de razonamiento, para poder revisarla después. | Must | [[PENDIENTE]] | Hecho |
| HU-11 | Como dueño, quiero preguntar cómo se llegó a un nodo, para ver la cadena hasta las fuentes. | Must | [[PENDIENTE]] | Hecho |
| HU-12 | Como dueño, quiero las preguntas de qué pensaba, qué se parece, qué decidí, qué lo respalda y dónde me contradigo, para interrogar la memoria sin armar la consulta a mano. | Must | [[PENDIENTE]] | Hecho |
| HU-13 | Como dueño, quiero ver patrones de qué tipo de cosas capturo por mes, para tener una primera lectura de mi actividad. | Could | [[PENDIENTE]] | Hecho |
| HU-14 | Como dueño, quiero que un hecho o una hipótesis nuevos se comparen con los parecidos y, si el modelo confirma el choque, quede marcado, para no enterarme solo cuando ya actué. | Must | [[PENDIENTE]] | Hecho |
| HU-15 | Como dueño, quiero registrar una decisión con su porqué y sus evidencias, sin que se fusione con otra parecida, para conservar cada decisión como un hecho distinto. | Must | [[PENDIENTE]] | Hecho |

HU-13 está Hecho porque el endpoint existe (`memory/src/application/services/cognitive_queries.py`). El agente que detecta sesgos y ciclos, descrito en `plan/05-automatizacion.md`, es otra historia: HU-33.

#### Épica E4. Entrada única y canales

Gateway, Traefik en el compose, CLI, REST, WhatsApp, pipeline, OCR, transcripción y aprobaciones por el canal. `plan/03-gateway-comunicacion.md`, tareas marcadas. Telegram se añadió después y está en el código.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-16 | Como dueño, quiero entrar con una contraseña y que, sin credencial, nadie use la API, para que la memoria no quede abierta. | Must | [[PENDIENTE]] | Hecho |
| HU-17 | Como dueño, quiero que una acción sensible y la alta o la activación de una rutina exijan mi sesión y no la clave de los servicios, para que un canal no apruebe en mi nombre. | Must | [[PENDIENTE]] | Hecho |
| HU-18 | Como dueño, quiero capturar un texto desde la consola, la CLI o REST y que pase por el mismo pipeline, para no depender de un solo canal. | Must | [[PENDIENTE]] | Hecho |
| HU-19 | Como dueño, quiero mandar un texto, una foto, un audio o un PDF por WhatsApp y que quede en la memoria, para capturar donde ya converso. | Should | [[PENDIENTE]] | Hecho |
| HU-20 | Como dueño, quiero escribirle a un bot de Telegram y que me conteste con el asistente, para usar la memoria desde ese chat. | Should | [[PENDIENTE]] | Hecho |
| HU-21 | Como dueño, quiero que una imagen, un PDF o un audio se conviertan en texto antes de guardarse, para poder buscarlos después. | Should | [[PENDIENTE]] | Hecho |
| HU-22 | Como dueño, quiero que una capacidad sensible se detenga hasta que yo diga que sí, para no ejecutarla de paso. | Must | [[PENDIENTE]] | Hecho |

#### Épica E5. Consola, MCP y captura móvil

`plan/04-interfaces.md` marca las tres tareas hechas. El Deploy Gate 4 deja abierta la comprobación del gesto de instalar la PWA y de la sincronización de punta a punta (`plan/07-runway-a-produccion.md`). Por eso HU-25 sigue Pendiente.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-23 | Como dueño, quiero ver en la consola el grafo, la línea de tiempo, la explicación, las preguntas, las contradicciones y las aprobaciones, para no depender de la API. | Must | [[PENDIENTE]] | Hecho |
| HU-24 | Como asistente externo, quiero buscar, guardar, pedir contexto, hacer las preguntas cognitivas y explicar un nodo por MCP, para usar MindOS como memoria de largo plazo. | Should | [[PENDIENTE]] | Hecho |
| HU-25 | Como dueño, quiero instalar la consola en el teléfono, compartir hacia ella y capturar sin red, para no esperar a tener conexión. | Could | [[PENDIENTE]] | Pendiente |

#### Épica E6. Asistente, rutinas y consola de estadísticas

Fases 7, 8 y 9. Quedan sin hacer `F8-T9` y `F8-T14` (`plan/09-agente-y-consola.md`). La persistencia en Postgres del asistente está hecha (`plan/README.md`, fase 9).

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-26 | Como dueño, quiero conversar con un asistente que busque en mi memoria y cite los títulos, para no recibir un recuerdo inventado. | Must | [[PENDIENTE]] | Hecho |
| HU-27 | Como dueño, quiero que el asistente consulte la web cuando el dato no está en mi memoria, y que no lo presente como si yo lo hubiera guardado, para separar recuerdo y fuente externa. | Should | [[PENDIENTE]] | Hecho |
| HU-28 | Como dueño, quiero que una rutina propuesta por el asistente no corra hasta que yo la active, y que pueda pausarla o archivarla sin borrarla, para controlar lo que se ejecuta solo. | Must | [[PENDIENTE]] | Hecho |
| HU-29 | Como dueño, quiero ver en la portada cuánta memoria hay y cuánto están costando el chat y las rutinas, para darme cuenta del uso. | Should | [[PENDIENTE]] | Hecho |
| HU-30 | Como dueño, quiero que la conversación, las rutinas y el uso sobrevivan a un reinicio cuando el almacén del agente es Postgres, para no perder el historial al apagar el servicio. | Should | [[PENDIENTE]] | Hecho |
| HU-31 | Como dueño, quiero conectar calendario o correo al asistente y que lo que escriba pase por mi aprobación, para actuar fuera de la memoria sin darle carta blanca. | Won't | [[PENDIENTE]] | Pendiente |
| HU-32 | Como operador, quiero decidir qué pasa con los streams `mindos.comms.outbound` y `mindos.memory`, que se publican y nadie consume, para no dejar eventos huérfanos. | Could | [[PENDIENTE]] | Pendiente |

#### Épica E7. Automatización que todavía no está

`plan/05-automatizacion.md` deja las seis tareas sin marcar. No hay historias Hecho en esta épica.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-33 | Como dueño, quiero que el sistema resuma, enlace y ajuste la importancia de lo que llevo guardado, para no depender de acordarme de consolidar. | Could | [[PENDIENTE]] | Pendiente |
| HU-34 | Como dueño, quiero recibir un digest con ideas dormidas que vuelven a importar, para que una nota vieja pueda reaparecer. | Could | [[PENDIENTE]] | Pendiente |
| HU-35 | Como dueño, quiero pedir «investiga X» y que el hallazgo quede como episodio con evidencias, para explicarlo después con las fuentes. | Could | [[PENDIENTE]] | Pendiente |
| HU-36 | Como dueño, quiero promover una hipótesis a hecho cuando la evidencia baste, con mi confirmación en los pasos sensibles, para que el estado de la nota cambie con una razón. | Could | [[PENDIENTE]] | Pendiente |
| HU-37 | Como operador, quiero un reporte repetible de la calidad del razonamiento, para saber si las citas y las explicaciones se sostienen. | Won't | [[PENDIENTE]] | Pendiente |

La investigación web del asistente (HU-27) no sustituye a HU-35: aquella contesta un turno; esta escribe un episodio de investigación en el Thinking Graph, y el plan la deja en F5-T3.

#### Épica E8. Producción

El checklist de salida de `plan/README.md` §5 está sin marcar. Varias puertas del runway piden el servidor, un restore probado o el CI remoto (`plan/07-runway-a-produccion.md`, `plan/06-produccion-despliegue.md`). El código de Traefik, auth y respaldos como intención ya está escrito; la comprobación en el servidor no.

| ID | Historia | Prioridad | Puntos | Estado |
|---|---|---|---|---|
| HU-38 | Como operador, quiero levantar el stack con Docker y ver los healthchecks en verde, para repetir el arranque en la máquina de la demo. | Should | [[PENDIENTE]] | Pendiente |
| HU-39 | Como operador, quiero que desde fuera solo se alcance Traefik por TLS, para no publicar Postgres, Redis ni los servicios. | Should | [[PENDIENTE]] | Pendiente |
| HU-40 | Como operador, quiero un respaldo automático y un restore ya probado, para recuperar la memoria si el disco falla. | Should | [[PENDIENTE]] | Pendiente |
| HU-41 | Como operador, quiero métricas, trazas y una alerta cuando un servicio caiga, para enterarme sin mirar la consola del contenedor. | Could | [[PENDIENTE]] | Pendiente |
| HU-42 | Como equipo, quiero el CI remoto en verde en cada push, para no descubrir un fallo el día de la entrega. | Should | [[PENDIENTE]] | Pendiente |

[[PENDIENTE: ¿qué cambiarías de esta decisión? HU-31 y HU-37 están en Won't porque el plan no las ha empezado y no caben en lo que el código demuestra. Si la profesora espera verlas, súbelas de prioridad y acepta que el estado sigue siendo Pendiente.]]

### Tablero de requerimientos

El tablero no repite las 42 historias. Agrupa el estado actual del plan. **En curso** está vacío: ninguna tarea del plan está marcada a medias. Lo construido y verificado en código va a **Hecho**. Lo construido cuya comprobación en servidor, CI remoto o gesto del sistema operativo sigue abierta va a **En revisión**. Lo no iniciado va a **Por hacer**.

| Por hacer | En curso | En revisión | Hecho |
|---|---|---|---|
| Fase 5 completa: consolidación, digest, investigación que escribe episodios, ciclo de vida del conocimiento, scheduler de esos jobs y evaluador (HU-33 a HU-37). | — | Arranque del stack en el servidor y healthchecks (HU-38). El plan dice que el código de las fases 0 y 1 está hecho y falta la verificación en línea. | Fundaciones F0, núcleo F1 y Thinking Graph F2, en código (`plan/00-fundaciones.md`, `plan/01-knowledge-core.md`, `plan/02-thinking-graph.md`). |
| Conectores MCP externos de calendario o correo, con aprobación de lo que escribe (HU-31, F8-T9). | — | PWA: manifest, service worker y cola escritos; falta el gesto de instalar y la sincronización de punta a punta (HU-25). | Gateway, canales CLI/REST/WhatsApp, pipeline, OCR y transcripción (F3). Telegram, en código. |
| Decisión sobre los streams que nadie consume (HU-32, F8-T14). | — | Checklist de producción: solo 443 visto desde fuera, restore probado, observabilidad, CI remoto, runbook (`plan/README.md` §5, HU-39 a HU-42). | Consola, servidor MCP y las siete preguntas por el Gateway (F4, salvo la puerta de la PWA). |
| Canal de correo, nombrado en el objetivo de la fase 3 y sin código en `comms/`. | — | — | Asistente Claude, investigación web, rutinas con activación humana, estadísticas y persistencia en Postgres (F7, F8 salvo T9 y T14, fase 9). |
| Multiusuario, dejado como futuro en `plan/README.md`. | — | — | Regla de que la clave de servicio no resuelve aprobaciones ni crea o activa rutinas (F8-T11, F8-T15). |

[[PENDIENTE: el día que alguien empiece F8-T9 o el despliegue, mueve esa fila a En curso y pon la fecha. Hoy el plan no autoriza a dejar nada en esa columna.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión? Separar «código hecho» de «comprobado en el servidor» llena En revisión. ¿Prefieres contar como Hecho solo lo que puedas mostrar en la demo?]]

## Referencias

- El formato de historia («Como… quiero… para…») y la prioridad MoSCoW son los que pide este artefacto. El estado sale de las casillas del plan, no de una herramienta de gestión.
- Archivos del repositorio en los que se basa: `plan/README.md`, `plan/00-fundaciones.md`, `plan/01-knowledge-core.md`, `plan/02-thinking-graph.md`, `plan/03-gateway-comunicacion.md`, `plan/04-interfaces.md`, `plan/05-automatizacion.md`, `plan/06-produccion-despliegue.md`, `plan/07-runway-a-produccion.md`, `plan/08-asistente-personal-claude.md`, `plan/09-agente-y-consola.md`, `memory/src/application/services/cognitive_queries.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
