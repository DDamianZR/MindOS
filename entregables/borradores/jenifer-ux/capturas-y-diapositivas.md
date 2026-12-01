# Plan de capturas para el video

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Implementación y Pruebas |
| Responsable | Jenifer |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Diez tomas, una por diapositiva. El orden sigue el recorrido de `docs/demo/guia-demo.md` y los pasos de `dashboard/src/content/guia-demo.ts`. Cada toma usa datos que inserta `scripts/demo_escom.py`. La guía interactiva se abre en `/inicio?guia=1`: deja la búsqueda, el nodo o la pregunta preparados, y el envío lo hace quien presenta.

Antes de grabar, el propio guion pide: cargar `.env.pruebas` (usuario `damian`), `python scripts/dev_stack.py`, `npm --prefix dashboard run dev` y `python scripts/demo_escom.py`. Sin esa carga, Inicio puede decir que la memoria está vacía y la guía avisa «No encontré «…». ¿Cargaste la demo con python scripts/demo_escom.py?».

[[PENDIENTE: duración máxima del video y si cada diapositiva lleva título más una frase dicha, como lo pida el PDF del curso.]]

[[PENDIENTE: ¿qué cambiarías de este orden de diez tomas?]]

| N.º | Pantalla | Ruta | Qué debe verse | Dato de `scripts/demo_escom.py` | Quién la presenta |
|---|---|---|---|---|---|
| 1 | Entrar | `/login` | El vacío con «Tu memoria te estaba esperando» y el formulario «Entrar». Tras entrar, el salto a Inicio. Si la toma es la consola publicada contra un Gateway en localhost, se ve la insignia «Vista previa» y no se intenta el login. | Usuario de la demo: `damian` (`AUTHOR` en el script; el usuario de acceso es el de `.env.pruebas`, también `damian` según `docs/demo/guia-demo.md`). | [[PENDIENTE]] |
| 2 | Inicio | `/inicio` | La banda «Todo lo que sabes, con su porqué.», las cifras (objetos y las dos contradicciones) y «Qué hay en tu memoria» por tipo y por origen. | Los objetos de `NODES` (proyectos, personas, notas, tareas, hechos, hipótesis de la lluvia) más las decisiones de `DECISIONS`. Orígenes en `NODES`: `cli`, `image` (horario del SAES), `audio` (nota de voz de Redes Neuronales), `web` (RDD2022), `whatsapp`, `pdf`. | [[PENDIENTE]] |
| 3 | Buscar | `/search?q=examen+redes+neuronales` | Resultados de esa frase y el panel de una nota abierta, con su origen. La guía también pide mostrar después `baches noche charcos`. | «Redes Neuronales: lo que entra en el segundo parcial», origen `audio` / `nota-de-voz://2026-11-23-rnap`. En la segunda búsqueda: «Los falsos positivos de noche son charcos», origen `whatsapp` del grupo `tt-baches`, remitente Andrea. | [[PENDIENTE]] |
| 4 | Grafo | `/graph?node_id=` (lo resuelve la guía) | El lienzo a partir del TT: equipo, directora, pregunta del detector, pruebas, decisiones y la idea del mapa. Un nodo seleccionado con el panel. | Semilla «Trabajo Terminal: detección de baches con visión por computadora». Relaciones en `RELATIONS` y `DECISIONS`: Andrea y Luis `PART_OF`, Dra. Elena Ríos `RELATED_TO`, pruebas `ANSWERS` a la pregunta del detector. | [[PENDIENTE]] |
| 5 | Línea de tiempo | `/timeline?node_id=` | Tres versiones de «Objetivo general del Trabajo Terminal» y el control «Momento» movido hacia atrás. | `TT_OBJECTIVE_VERSIONS`: v1 app con la cámara del celular (agosto); v2 video propio de la CDMX (septiembre); v3 tiempo real, RDD2022 y video propio (noviembre). El mes está en el texto. | [[PENDIENTE]] |
| 6 | Contradicciones | `/contradictions?tema=TT1+diciembre` | El par de la fecha y, en una segunda búsqueda, el del protocolo. | `CONTRADICTIONS`: «La evaluación de TT1 es el 12 de diciembre» (WhatsApp) contra «Aviso de la CATT: evaluaciones de TT1 del 8 al 10 de diciembre» (PDF), confianza 0.9. Segundo par: «El protocolo dice que el dataset será 100 % propio» contra «Decisión: preentrenar con RDD2022 y afinar con video propio», confianza 0.85. Tema de la guía para el segundo: `protocolo dataset`. | [[PENDIENTE]] |
| 7 | Razonamiento | `/explain?node_id=` | La ficha «Decisión: YOLOv8s como detector del TT», su evidencia y el episodio plan → ejecución → revisión → conclusión. | `DECISIONS` / `d_yolo`: YOLOv8s a 23 FPS y mAP@0.5 0.61 contra Faster R-CNN a 4 FPS y 0.64. Episodio con meta «Comparar detectores para baches en tiempo real en un celular de gama media». | [[PENDIENTE]] |
| 8 | Asistente | `/assistant?pregunta=` | La pregunta ya escrita, el envío, el margen de fuentes y al menos una cita. Sin la barra de modo demostración: hace falta `ANTHROPIC_API_KEY`. | Pregunta de la guía: «¿Qué tengo que entregar antes del 10 de diciembre?». En la memoria están la tarea de TT1, el parcial del 4 de diciembre («Redes Neuronales: lo que entra en el segundo parcial») y la exposición de PLN del 10 de diciembre. | [[PENDIENTE]] |
| 9 | Capturar | `/capture?texto=` | La nota ya escrita y, tras «Guardar», el aviso «Capturado (id …). Se procesará en segundo plano.» | Texto de la guía, que no está en `NODES`: «La Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos de 2023 en adelante.» | [[PENDIENTE]] |
| 10 | Rutinas | `/routines` | Las dos rutinas de la demo, con su horario. No pulsar «Ejecutar ahora» salvo que se acepte el gasto de la API (la guía lo advierte). | «Resumen del domingo: pendientes de la semana», cron `0 20 * * 0`. «Repaso antes del parcial de Redes Neuronales», cron `0 21 3 12 *`. Zona `America/Mexico_City`. | [[PENDIENTE]] |

La frase que se dice en cada diapositiva está en «Qué decir» de `docs/demo/guia-demo.md`. Aquí no se copia como guion cerrado.

[[PENDIENTE: reescribir en palabras propias la frase de cada diapositiva. El guion del repo es material de apoyo, no el texto de la entrega.]]

### Tomas que caben solo si sustituyen a una de las diez

El tope es diez. Estas dos no se suman: reemplazan a la 9 o a la 10.

| Si se cambia | Pantalla | Ruta | Qué debe verse | Dato | Quién |
|---|---|---|---|---|---|
| Sustituye a la 9 | Chat de Telegram | No es una ruta de la consola. El canal está en `telegram/src/application/services/conversation_service.py`. | El mensaje «Guarda que la Dra. Ríos pidió…» y la respuesta del bot. Una foto o una nota de voz debe verse solo si se quiere mostrar el aviso «Por ahora solo leo mensajes de texto.» | El mismo texto de la toma 9. La cuenta tiene que estar en `TELEGRAM_ALLOWED_USER_IDS`. | [[PENDIENTE]] |
| Sustituye a la 10 | Aprobaciones | `/approvals` | Con la demo sola se ve «No hay nada esperando tu aprobación.» Para mostrar «Aprobar» / «Rechazar» y luego «Aprobada» o «Rechazada» hace falta un registro `pending`, y el script no lo crea. | Ninguno en `demo_escom.py`. | [[PENDIENTE]] |

> **Aviso:** la pantalla Capturar envía a `POST /api/v1/comms/inbound`, y `scripts/dev_stack.py` no
> levanta Comms. Con el arranque de la demo esa captura falla (502). Para la toma 9 conviene usar
> Telegram o pedirle al asistente «guarda que…».

[[PENDIENTE: elegir si el video enseña Telegram en lugar de Capturar, y si enseña Aprobaciones en lugar de Rutinas. Si Aprobaciones entra, anotar qué capacidad se usó para dejar una pendiente.]]

[[PENDIENTE: ¿qué cambiarías de cerrar en Rutinas y dejar fuera `/produccion`, que el guion ofrece solo «si hay tiempo»?]]

### Comprobación rápida antes de exportar el video

| Síntoma que documenta el guion | Qué se ve | Qué hacer, según `docs/demo/guia-demo.md` |
|---|---|---|
| Memoria vacía en Inicio | «Tu memoria está vacía» | Volver a correr `python scripts/demo_escom.py` |
| La guía no encuentra el nodo | «No encontré «…». ¿Cargaste la demo con python scripts/demo_escom.py?» | Cargar la demo y pulsar Siguiente |
| Asistente en demostración | La barra de `ANTHROPIC_API_KEY` | Poner la clave y reiniciar `dev_stack.py` |
| Búsqueda pobre | Hace falta la palabra que está en la nota | Usar `baches`, `beca`, `parcial` si el proveedor de embeddings es el léxico |

[[PENDIENTE: anotar el día de la grabación, la resolución y si se grabó con `?guia=1` visible o con el panel oculto.]]

## Referencias

- Guion de demostración del propio repositorio: `docs/demo/guia-demo.md`. [[PENDIENTE: la rúbrica o la diapositiva del PDF del curso que pide el video y el máximo de capturas]]
- Archivos del repositorio en los que se basa: `scripts/demo_escom.py`, `docs/demo/guia-demo.md`, `dashboard/src/content/guia-demo.ts`, `dashboard/src/components/guide/DemoGuide.tsx`, `dashboard/src/app/login/page.tsx`, `dashboard/src/app/(dashboard)/inicio/page.tsx`, `dashboard/src/app/(dashboard)/search/page.tsx`, `dashboard/src/app/(dashboard)/graph/page.tsx`, `dashboard/src/app/(dashboard)/timeline/page.tsx`, `dashboard/src/app/(dashboard)/contradictions/page.tsx`, `dashboard/src/app/(dashboard)/explain/page.tsx`, `dashboard/src/app/(dashboard)/assistant/page.tsx`, `dashboard/src/app/(dashboard)/capture/page.tsx`, `dashboard/src/app/(dashboard)/routines/page.tsx`, `dashboard/src/app/(dashboard)/approvals/page.tsx`, `dashboard/src/components/TopNav.tsx`, `telegram/src/application/services/conversation_service.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
