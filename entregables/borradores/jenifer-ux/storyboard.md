# User Interface Flow Diagram (storyboard)

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Diseño |
| Responsable | Jennifer |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Tres tareas de la persona dueña de MindOS, contadas escena por escena. El storyboard ya publicado, «Capturar y recuperar» (compartir, cola, preguntar, citar, abrir `/explain`), está en [Storyboard](/diagrams?d=5.6). Este documento no lo redibuja: cubre capturar, preguntar al asistente y resolver una aprobación, con Telegram como captura alterna de la primera tarea.

La memoria de las escenas es la de `scripts/demo_escom.py` (estudiante ficticio de Ingeniería en IA en la ESCOM, autor `damian`). Esa carga crea notas, tres versiones del objetivo del TT, dos contradicciones, un episodio de razonamiento y dos rutinas. No crea una aprobación pendiente.

Cada escena lleva un hueco para la captura. El plano de tomas del video está en `entregables/borradores/jenifer-ux/capturas-y-diapositivas.md`.

[[PENDIENTE: ¿qué cambiarías de contar solo estas tres tareas y dejar grafo, línea de tiempo y contradicciones fuera del storyboard?]]

### Tarea 1. Capturar una nota en la consola

Texto que la guía deja escrito en `/capture?texto=`: «La Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos de 2023 en adelante.» (`dashboard/src/content/guia-demo.ts`, paso `capturar`).

#### Escena 1. Llegar a Capturar

| | |
|---|---|
| Pantalla | Inicio, luego Capturar. Rutas `/inicio` y `/capture`. |
| Qué ve | Si no hay sesión, «Cargando…» y después Entrar. Con sesión, la portada «Todo lo que sabes, con su porqué.» y el botón «Capturar algo». En Capturar: título «Capturar», continuación «una idea, un archivo, una nota de voz», campo Nota, campo Archivo (`image/*`, `audio/*`, `.pdf`) y botón «Guardar». |
| Qué hace | Entra si hace falta. Pulsa «Capturar algo», o Memoria → Capturar, o el botón «Capturar» de la barra (visible en `sm`–`lg` y otra vez desde `xl`). |
| Qué cambia | La URL pasa a `/capture`. El guard conserva el destino en `from` si hubo que entrar antes. |

[[PENDIENTE: captura de pantalla]]

#### Escena 2. Escribir y guardar

| | |
|---|---|
| Pantalla | Capturar, `/capture`. |
| Qué ve | El placeholder «Una idea, una cita, algo que no quieres olvidar». Con la guía, el textarea ya trae la frase de la Dra. Ríos. «Guardar» está deshabilitado si no hay texto ni archivo. |
| Qué hace | Revisa el texto y pulsa «Guardar». |
| Qué cambia | El botón pasa a «Guardando…». Si el Gateway responde, el texto de éxito es «Capturado (id » más los primeros 8 caracteres de `message_id` más «…). Se procesará en segundo plano.» El formulario queda vacío. |

[[PENDIENTE: captura de pantalla]]

#### Escena 3. Comprobar que quedó en la memoria

| | |
|---|---|
| Pantalla | Buscar, `/search`. |
| Qué ve | Campo «Qué buscas», «Cuántos» (de 1 a 20) y la lista «Resultados». La guía propone buscar `trabajos relacionados artículos`. |
| Qué hace | Escribe esa frase y pulsa «Buscar». Abre el resultado. |
| Qué cambia | El botón dice «Buscando…» y luego aparecen resultados. El panel muestra título, identificador y «Ver cómo llegué a esto». La guía avisa que en local, sin Redis, la captura tarda unos segundos en poder buscarse (`docs/demo/guia-demo.md`). |

[[PENDIENTE: captura de pantalla]]

Si el envío no completa (el `fetch` no vuelve), la misma pantalla no muestra error: encola en IndexedDB y dice «Sin conexión: la captura se guardó y se enviará sola en cuanto vuelva la red.» Arriba puede aparecer «N captura(s) esperando conexión para sincronizar.» con «Reintentar ahora». Un `ApiError` del Gateway sí es error: el `detail` más «Revisa la conexión y vuelve a intentarlo.», o «No se pudo capturar. Revisa la conexión y vuelve a intentarlo.» Un archivo que no es imagen, audio ni PDF muestra «Este tipo de archivo no se transcribe solo. Añade una nota en el texto. Si llega vacío, se descarta.»

[[PENDIENTE: ¿qué cambiarías de tratar el fallo de red como éxito en cola, y el error del Gateway como aviso que no se reintenta solo?]]

### Tarea 1, canal alterno. Capturar desde Telegram

Telegram no abre `/capture`. Un mensaje de texto de una cuenta autorizada es un turno del mismo asistente (`telegram/src/application/services/conversation_service.py`). Guardar ocurre si la persona lo pide y el asistente usa la herramienta `save_memory` (`agents/src/application/assistant/toolbox.py`), con origen `kind: agent` y `captured_via: assistant`. El saludo lo dice así: «Puedes preguntarme por tus notas, pedirme que guarde algo («guarda que…»)». La guía de demo pide escribir desde el celular: «Guarda que la Dra. Ríos pidió…» (`docs/demo/guia-demo.md`, paso 8).

#### Escena A. Cuenta todavía no autorizada

| | |
|---|---|
| Pantalla | Chat de Telegram con el bot. No hay ruta de la consola. |
| Qué ve | «Este es un asistente privado y tu cuenta no está autorizada.» más el ID numérico y la instrucción de agregarlo a `TELEGRAM_ALLOWED_USER_IDS`. |
| Qué hace | Quien presenta copia el ID, lo pone en el `.env` y reinicia el canal. |
| Qué cambia | El mensaje no llega al asistente. Tras el reinicio, esa cuenta sí entra. |

[[PENDIENTE: captura de pantalla]]

#### Escena B. Pedir que guarde

| | |
|---|---|
| Pantalla | El mismo chat, cuenta ya listada en `TELEGRAM_ALLOWED_USER_IDS`. |
| Qué ve | Si escribe `/start`, `/ayuda` o `/help`, el texto `WELCOME` (presentación, «guarda que…», `/nueva`, `/ayuda`). Mientras piensa, el bot envía la acción de «escribiendo» cada 4 s. |
| Qué hace | Escribe «Guarda que la Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos de 2023 en adelante.» |
| Qué cambia | El servicio llama al asistente del Gateway. Si la herramienta `save_memory` corre, la nota queda en la memoria. La respuesta llega en uno o más mensajes, con fuentes al final cuando las hay. |

[[PENDIENTE: captura de pantalla]]

#### Escena C. Verla en la consola

| | |
|---|---|
| Pantalla | Buscar, `/search`. |
| Qué ve | Resultados de `trabajos relacionados artículos`. |
| Qué hace | Busca esa frase, la misma que en la escena 3 de la consola. |
| Qué cambia | La nota capturada por el asistente aparece junto al resto de la memoria de demostración. |

[[PENDIENTE: captura de pantalla]]

Otros textos reales de este canal, por si la toma sale mal: foto o nota de voz → «Por ahora solo leo mensajes de texto.»; comando desconocido → «No conozco ese comando. Usa /nueva o /ayuda, o escríbeme sin barra.»; otro mensaje mientras responde → «Sigo respondiendo tu mensaje anterior. Espera un momento y vuelve a escribirme.»; stack caído → «No pude comunicarme con MindOS. Revisa que el stack esté en marcha e inténtalo otra vez.»; `/nueva` → «Listo, empezamos una conversación nueva.»

[[PENDIENTE: ¿qué cambiarías de usar el asistente (y no un formulario de captura) como camino de Telegram?]]

### Tarea 2. Preguntar al asistente

Pregunta que la guía deja en `/assistant?pregunta=`: «¿Qué tengo que entregar antes del 10 de diciembre?» (`guia-demo.ts`, paso `asistente`). Hace falta `ANTHROPIC_API_KEY` para que no aparezca la barra «Modo demostración: el asistente busca en tu memoria pero no razona hasta que configures ANTHROPIC_API_KEY.» (`TopNav.tsx`).

#### Escena 1. La conversación vacía

| | |
|---|---|
| Pantalla | Asistente, `/assistant`. |
| Qué ve | «¿Qué quieres recordar?» y cinco comienzos: «¿Qué decidí sobre », «¿Qué pensaba hace seis meses sobre », «¿En qué me estoy contradiciendo cuando hablo de », «Resume lo que sé sobre », «Anota esto: ». Abajo, el campo «Mensaje para el asistente» (placeholder «Pregunta a tu memoria o dicta una nota»). Si el proveedor es `demo`, la nota al pie dice «Modo demostración: sin API key de Claude». |
| Qué hace | Entra por Asistente, por «Preguntar» en Inicio o en la barra. Puede pulsar un comienzo o usar la pregunta ya escrita por `?pregunta=`. |
| Qué cambia | El comienzo elegido se copia al campo. La query no envía sola el mensaje. |

[[PENDIENTE: captura de pantalla]]

#### Escena 2. El turno en curso

| | |
|---|---|
| Pantalla | La misma, ya con un turno. |
| Qué ve | La pregunta en una pastilla. Un estado «Leyendo tu mensaje», «Pensando» o la etiqueta de la herramienta que corre, con puntos suspensivos. En `lg` o más, el margen «Fuentes de esta respuesta»; por debajo, el desplegable «Fuentes consultadas (n)» o «Qué consultó». El botón pasa a «Detener». |
| Qué hace | Pulsa Enviar (el control solo tiene el nombre accesible «Enviar») o Enter. Mayús+Enter inserta un salto. |
| Qué cambia | Llega la prosa. Las citas de memoria con `node_id` quedan subrayadas y enlazan a `/explain?node_id=`. Una fuente web queda como cita sin ese enlace. `conversation_id` se guarda en `sessionStorage`. |

[[PENDIENTE: captura de pantalla]]

#### Escena 3. Seguir una cita

| | |
|---|---|
| Pantalla | Razonamiento, `/explain?node_id=…`. |
| Qué ve | «Razonamiento», el identificador relleno, y al explicar: título, contenido, «Evidencia de respaldo» y «Episodios que lo produjeron o citaron». Para la decisión de YOLOv8s el episodio de la demo trae plan, ejecución, revisión y conclusión (`scripts/demo_escom.py`, `load_reasoning_episode`). |
| Qué hace | Pulsa una cita ««…»» o una fuente del margen. |
| Qué cambia | Sale de la conversación y abre la explicación de ese nodo. «Conversación nueva» vacía los turnos de esta pestaña; no borra la memoria. |

[[PENDIENTE: captura de pantalla]]

Si el turno falla, el aviso es el `detail` del `ApiError`, o «No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.», o «La conexión se cortó antes de que terminara la respuesta.» Detener muestra «Respuesta detenida antes de terminar.» En error o detenido, el último turno ofrece «Volver a intentar». Si al entrar no hay servicio de agentes: «No se pudo contactar al servicio de agentes. Revisa que esté en marcha.» (o el `detail` si el estado HTTP es menor que 500).

[[PENDIENTE: ¿qué cambiarías de abrir la cita en `/explain` y sacar a la persona de la conversación?]]

### Tarea 3. Resolver una aprobación

La bandeja lista registros `pending` (`agents/src/api/approvals_router.py`, comentario de `list_pending_approvals`). `scripts/demo_escom.py` no inserta ninguno: después de cargar la demo, la pantalla está en el estado vacío. Las escenas 2 y 3 describen lo que el código pinta cuando sí hay una.

[[PENDIENTE: decidir cómo provocar una aprobación real para grabar estas escenas (qué capacidad con `requires_approval` y qué meta), porque la memoria de demostración no trae una.]]

#### Escena 1. La bandeja vacía

| | |
|---|---|
| Pantalla | Aprobaciones, `/approvals`. Se llega por Agentes → Aprobaciones. |
| Qué ve | Título «Aprobaciones», continuación «lo que el agente espera de ti», descripción «Acciones que el agente detuvo hasta que tú las confirmes.» y el botón «Actualizar». Vacía: «No hay nada esperando tu aprobación.» y «Cuando el agente pause una acción, aparecerá aquí.» |
| Qué hace | Abre la sección Agentes y entra a Aprobaciones. Puede pulsar «Actualizar». |
| Qué cambia | Mientras carga, «Cargando lo que espera tu aprobación. Espera un momento.» y dos esqueletos. Al terminar, la lista o el vacío. |

[[PENDIENTE: captura de pantalla]]

#### Escena 2. Leer lo que el agente detuvo

| | |
|---|---|
| Pantalla | La misma, con al menos un pendiente. |
| Qué ve | Tarjeta de tono acento. Nombre de la capacidad (`capability_name`), fecha `toLocaleString("es")`, tabla «Parámetros de la acción» (o «Esta acción no lleva parámetros.»), y la línea «episodio » + 8 caracteres + « · paso » + `step_id`. Si hay `reply_to`, añade « · aviso por » y el `provider`. Botones «Aprobar» y «Rechazar». |
| Qué hace | Lee capacidad, parámetros y episodio. Elige Aprobar o Rechazar. |
| Qué cambia | El botón pulsado pasa a «Guardando…» y el otro queda deshabilitado mientras `resolving` apunta a ese id. |

[[PENDIENTE: captura de pantalla]]

#### Escena 3. La decisión queda en la misma lista

| | |
|---|---|
| Pantalla | La misma. |
| Qué ve | La tarjeta sale del bloque pendiente y baja a la lista resuelta, con «Aprobada» en color de éxito o «Rechazada» en slate. |
| Qué hace | Nada más, o «Actualizar». |
| Qué cambia | El estado local marca ese id como `approved` o `rejected`. «Actualizar» vuelve a pedir solo las pendientes y limpia las ya resueltas de la vista. |

[[PENDIENTE: captura de pantalla]]

Errores de esta pantalla: al cargar, el `detail` (si viene) seguido de «Actualiza la lista e inténtalo de nuevo.»; si no hay `detail`, solo esa frase. Al resolver, el `detail` seguido de «Inténtalo de nuevo.», o solo «Inténtalo de nuevo.»

[[PENDIENTE: ¿qué cambiarías de resolver en la misma página, sin una pantalla de confirmación distinta para Aprobar y para Rechazar?]]

## Referencias

- Scott W. Ambler, *User Interface Flow Diagram* / storyboard (Agile Modeling). [[PENDIENTE: la fuente exacta que nombra el PDF del curso, con página]]
- Archivos del repositorio en los que se basa: `dashboard/src/content/diagrams/ux-ui.ts` (id 5.6), `dashboard/src/content/guia-demo.ts`, `docs/demo/guia-demo.md`, `scripts/demo_escom.py`, `dashboard/src/app/(dashboard)/capture/page.tsx`, `dashboard/src/app/(dashboard)/search/page.tsx`, `dashboard/src/app/(dashboard)/assistant/page.tsx`, `dashboard/src/app/(dashboard)/explain/page.tsx`, `dashboard/src/app/(dashboard)/approvals/page.tsx`, `dashboard/src/components/TopNav.tsx`, `dashboard/src/components/assistant/Composer.tsx`, `dashboard/src/components/assistant/AnswerProse.tsx`, `dashboard/src/components/assistant/Marginalia.tsx`, `dashboard/src/lib/offline-queue.ts`, `telegram/src/application/services/conversation_service.py`, `agents/src/application/assistant/toolbox.py`, `agents/src/api/approvals_router.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
