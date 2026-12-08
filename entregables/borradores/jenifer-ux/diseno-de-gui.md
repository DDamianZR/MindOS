# Diseño de la GUI

> **Borrador generado con IA — pendiente de revisión y reescritura por el equipo.**
> Este archivo es un punto de partida. Antes de entregarlo, la persona responsable lo revisa contra
> el sistema, lo reescribe con sus palabras, completa los `[[PENDIENTE: …]]` y borra este aviso.

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Disciplina | Requerimientos |
| Responsable | Jennifer |
| Revisó | [[PENDIENTE]] |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | [[PENDIENTE: fecha]] | Borrador con IA | Estructura inicial y primer contenido a partir del repositorio. |
| 1.0 | [[PENDIENTE]] | [[PENDIENTE]] | [[PENDIENTE: qué reescribiste, corregiste o agregaste]] |

## Contenido

Descripción de la interfaz de la consola para la especificación de requerimientos. Cada pantalla es un `page.tsx` real. Los textos entre comillas son los que muestra el código. El flujo de cómo se llega a cada una está en `entregables/borradores/jenifer-ux/flujo-de-navegacion.md` y en [Diagrama de navegación](/diagrams?d=5.7).

### Casos de uso de trabajo

El repositorio no numera CU-01 a CU-05. Los nombres de abajo salen de los casos dibujados en `docs/uml/src/comportamiento/casos-de-uso-captura.puml` y `docs/uml/src/comportamiento/casos-de-uso-consulta.puml`, agrupados para que cada pantalla de la consola tenga un identificador.

| Id | Caso (nombre en el UML) | Pantallas |
|---|---|---|
| CU-01 | Iniciar sesión (JWT) | `/`, `/login`; `/produccion` enlaza a Entrar y es pública |
| CU-02 | Capturar conocimiento (CLI · REST · Dashboard · MCP), más la cola offline | `/capture` |
| CU-03 | Buscar conocimiento (semántica) y explorar grafo, historial y viaje en el tiempo (as-of) | `/inicio`, `/search`, `/graph`, `/timeline` |
| CU-04 | Obtener contexto con citas, hacer las 7 preguntas, explicar un nodo, revisar contradicciones | `/assistant`, `/explain`, `/cognitive`, `/contradictions` |
| CU-05 | Resolver aprobación; las rutinas esperan activación humana | `/approvals`, `/routines` |

`/diagrams` es el catálogo de 78 diagramas. No coincide con un caso de esos cinco.

[[PENDIENTE: confirmar o reescribir CU-01 a CU-05 contra el documento de casos de uso del equipo. Si la numeración del equipo es otra, cambia la columna de cada pantalla.]]

[[PENDIENTE: ¿qué cambiarías de meter al asistente en CU-04 junto con explicar, y no en un caso aparte?]]

### Cromo común

Definido en `dashboard/src/app/globals.css`, `dashboard/src/components/ui.tsx` y `dashboard/src/components/TopNav.tsx`. El plan lo llama «consola de investigación sobre papel» (`plan/09-agente-y-consola.md`).

- Papel blanco, tinta `#17191c`, texto secundario `#5f636e` (el comentario del CSS anota 6.1:1 sobre blanco) y metadatos `#6b6f7a` (anota 5.0:1). El borde de campo `#c9cbd1` está anotado como 3:1 contra el blanco de al lado.
- Iris `#8052ff` es la acción principal. El comentario anota 4.9:1 con blanco encima. Un botón relleno iris por vista.
- Ámbar `#ffb829` solo como etiqueta sobre el vacío. El comentario dice que no se usa como texto sobre papel.
- Tintes fijos: sky = memoria, blush = pensamiento, peach = agente, mint = actividad.
- Tipografía: Inter para la interfaz, Newsreader para títulos sobre papel, JetBrains Mono para cron, zonas, identificadores y tokens (`dashboard/src/app/layout.tsx`). `html` lleva `lang="es"`.
- Foco visible: contorno de 2 px iris con 2 px de separación, en enlaces, botones, campos, `summary` y `[tabindex]`.
- El aviso de error es `ErrorNotice`: `role="alert"`, borde y texto `#b42318`. El esqueleto de carga es `Skeleton` (`aria-hidden`). El vacío es `EmptyState`.
- Botones del kit: `min-h-10`. Varios controles de formulario y del cajón suben a `min-h-11` o `min-h-12`.
- Ancho de trabajo de las privadas: `max-w-[1200px]`, padding `px-5`, salvo `/inicio` y `/assistant`, que ocupan el alto. Por debajo de `lg` el menú es un cajón; Escape lo cierra.
- La variante `dark:` está desactivada a propósito (`globals.css`). Hay `prefers-reduced-motion` para el aro de la guía, el cursor de la respuesta y los puntos de estado. La animación `drift-in` de Inicio y de Producción no entra en esa media query.
- Safe area: el login usa `env(safe-area-inset-top/bottom)`; el compositor del asistente, el inset inferior.

[[PENDIENTE: decisión de diseño y por qué — el contraste anotado en comentarios, el iris como única acción rellena, y dejar el tema claro fijo.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/` Raíz — CU-01

**Propósito.** Decidir el primer salto: con sesión a `/inicio`, sin sesión a `/login`.

**Elementos.** Una sola línea: «Cargando MindOS…».

**Estados.** Solo carga. No tiene vacío, error ni éxito propios.

**Mensajes de error.** Ninguno en esta página.

**Accesibilidad y responsive.** Texto `text-sm` centrado. No hay control que enfocar.

[[PENDIENTE: decisión de diseño y por qué — una raíz que no se queda, en vez de una portada pública.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/login` Entrar — CU-01

**Propósito.** Crear la sesión JWT contra `POST /api/v1/auth/login`. Una sola persona; no hay registro (`gateway/src/main.py`).

**Elementos.** Mitad vacía con la constelación y el título «Tu memoria te estaba esperando». Mitad papel: «Entrar», «Entra para conversar con lo que has guardado en MindOS.», campos Usuario y Contraseña (obligatorios, `autoComplete` `username` y `current-password`), botón «Entrar». En vista previa, insignia «Vista previa» y, si se intenta enviar, el aviso «Esta es una vista previa de la consola.» con enlace «Ver el camino a producción».

**Estados.**

| Estado | Qué se ve |
|---|---|
| Vacío | Formulario en blanco. Usuario toma el foco. |
| Cargando | El botón dice «Entrando…» y queda `disabled`. |
| Error | `ErrorNotice` con `id="login-error"`, referido por `aria-describedby` de los dos campos. |
| Éxito | No hay mensaje: `router.replace` hacia `from` o `/inicio`. |
| Vista previa | No llama al login. El aviso de arriba y el enlace a `/produccion`. |

**Mensajes de error.** «Usuario o contraseña incorrectos.» (`gateway/src/main.py`). «No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.» si el fallo no es `ApiError`.

**Accesibilidad y responsive.** En `lg` las dos mitades van en fila y el título del vacío sube de 32 px a 64 px (80 px en `xl`). Por debajo, la banda oscura mide 220 px de alto. Campos `min-h-12`. El botón de enviar es `h-12` y ancho completo.

[[PENDIENTE: decisión de diseño y por qué — partir la pantalla en vacío y formulario, y bloquear el login cuando el Gateway configurado es localhost y la página no.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/produccion` Camino a producción — CU-01 (puerta pública)

**Propósito.** Mostrar el plan de producción sin sesión. El comentario del archivo lo dice: página pública, fuera del grupo con sesión.

**Elementos.** Logo, «Entrar», título «De tu PC a tu servidor.», contadores de stages en curso, pendientes y diagramas (salidos de `PRODUCTION_STAGES` y `PRODUCTION_DIAGRAMS`), lista de stages con insignia Hecho / En curso / Pendiente, y un diagrama Mermaid por pieza. Pie: «Página pública: no incluye direcciones, dominios, puertos internos ni secretos.» y «Entrar a la consola».

**Estados.** El contenido es estático del módulo `dashboard/src/content/produccion.ts`. No hay vacío de datos remotos. Cada diagrama Mermaid pasa por carga, listo o error de sintaxis (mensajes en la sección de Diagramas).

**Mensajes de error.** Los del visor Mermaid, si un diagrama no dibuja.

**Accesibilidad y responsive.** Hero en una columna y, desde `md`, en dos. Stages: 1 columna, 2 desde `sm`, 4 desde `lg`. Anclas con `scroll-mt-8`.

[[PENDIENTE: decisión de diseño y por qué — esta página es pública y el resto de la consola no. Confirmar si CU-01 le queda bien o queda fuera de los cinco casos.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/inicio` Inicio — CU-03

**Propósito.** Resumen de la memoria y del agente, y salida hacia preguntar o capturar.

**Elementos.** Banda «Tu memoria de largo plazo», título «Todo lo que sabes, con su porqué.», botones «Preguntar» y «Capturar algo», constelación, cifras, «Qué hay en tu memoria» (por tipo y por origen), «Actividad de los últimos 30 días», «El agente» y «Pensamiento reciente» con enlace a `/explain?node_id=`.

**Estados.**

| Estado | Qué se ve |
|---|---|
| Cargando | Texto solo para lector de pantalla: «Cargando las cifras de tu memoria.», «Cargando las cifras del asistente.», «Cargando el pensamiento reciente.», más esqueletos. |
| Vacío | Si `nodes === 0`: «Tu memoria está vacía» y «Capturar la primera nota». Si no hay pensamiento reciente: «Aún no hay decisiones ni aprendizajes registrados…» y «Preguntar». |
| Error | Los dos mensajes fijos de abajo. Esta vista no pinta el `detail` del API. |
| Éxito | Cifras, barras, actividad y tarjetas recientes. |

**Mensajes de error.** «No se pudieron cargar las cifras de tu memoria. Comprueba la conexión e inténtalo de nuevo.» «No se pudieron cargar las cifras del asistente. Comprueba la conexión e inténtalo de nuevo.»

**Accesibilidad y responsive.** El `h1` visual está en la banda oscura; «Cifras» es un `h2` solo para lector de pantalla. Rejilla de cifras: 1, 2 (`sm`) y 4 (`lg`) columnas. Título del vacío: 52 / 68 / 88 px. Con la demo cargada, las cifras y las dos contradicciones son lo que la guía pide señalar (`docs/demo/guia-demo.md`).

[[PENDIENTE: decisión de diseño y por qué — la portada muestra estadísticas y no una lista de notas.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/assistant` Asistente — CU-04

**Propósito.** Un turno conversacional sobre la memoria, con herramientas y citas. También puede guardar si la persona dicta una nota («Anota esto: »); eso roza CU-02 y queda pendiente de cómo lo cuente el equipo.

**Elementos.** Vacío: «¿Qué quieres recordar?», la lista de comienzos y el compositor. Con turnos: pastilla de la pregunta, prosa, margen de fuentes desde `lg`, desplegable de fuentes por debajo, «Conversación nueva», «Detener» o «Enviar», pie con el nombre del modelo y, desde `sm`, «Enter envía, Mayús + Enter hace un salto de línea». Si una herramienta `create_routine` terminó bien: insignia «Rutina propuesta» y «Revisarla en Rutinas».

**Estados.**

| Estado | Qué se ve |
|---|---|
| Vacío | El título y los cinco comienzos. El envío está deshabilitado si no hay texto. |
| Cargando | «Leyendo tu mensaje», «Pensando» o el nombre de la herramienta en curso. |
| Error | `ErrorNotice` con el aviso del turno, y «Volver a intentar» en el último turno si ya no está en streaming. |
| Éxito | Prosa completa, citas y fuentes. Estado interno `done`. |
| Detenido | «Respuesta detenida antes de terminar.» |

**Mensajes de error.** «No se pudo contactar al servicio de agentes. Revisa que esté en marcha.» «La conexión se cortó antes de que terminara la respuesta.» «No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.» Más el `detail` cuando el fallo es `ApiError` (en el estado inicial, solo si el HTTP es menor que 500). La barra de demostración, si `provider === "demo"`: «Modo demostración: el asistente busca en tu memoria pero no razona hasta que configures ANTHROPIC_API_KEY.» El pie en ese modo: «Modo demostración: sin API key de Claude».

**Accesibilidad y responsive.** El campo tiene etiqueta «Mensaje para el asistente» solo para lector de pantalla. «Enviar» también. El margen de fuentes es `aside` con nombre «Fuentes de esta respuesta» y solo se muestra desde `lg`; antes va dentro de `details`. El compositor respeta el safe-area inferior. Enter no envía durante la composición de un IME.

[[PENDIENTE: decisión de diseño y por qué — citas subrayadas que sacan de la conversación hacia `/explain`, y el margen de fuentes solo al lado desde `lg`.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/search` Buscar — CU-03

**Propósito.** Encontrar notas por una frase y abrir el detalle.

**Elementos.** «Buscar», «en todo lo que guardaste», campo «Qué buscas», «Cuántos» de 1 a 20, botón «Buscar». Resultados, bloque «Contexto para citar» y panel `NodeDetailPanel` al elegir una fila.

**Estados.**

| Estado | Qué se ve |
|---|---|
| Vacío inicial | «Empieza con una frase» / «Describe el tema y pulsa Buscar.» Acción «Escribir la búsqueda». |
| Cargando | El botón dice «Buscando…». Tres esqueletos si aún no hay resultados. |
| Vacío de resultados | «No encontré nada con esas palabras.» o, en el contexto, «No hay contexto para citar con esas palabras.» |
| Error | Aviso de abajo. |
| Éxito | Lista «Resultados» y, si aplica, fragmentos citables. |

**Mensajes de error.** El `detail` del `ApiError`, o «No se pudo buscar.», y en ambos casos el componente añade « Revisa la conexión y vuelve a intentarlo.» Validación del campo vacío: «Escribe una frase sobre el tema.» En el panel: el `detail`, o «No se pudo cargar el nodo.», más la misma cola de reconexión.

**Accesibilidad y responsive.** Región `<search>` con nombre «Buscar en lo que guardaste». Un aviso `aria-live="polite"` (clase visualmente oculta) anuncia el resultado. El formulario es columna y, desde `sm`, fila. El panel entra al lado desde `lg` (`flex-col` / `lg:flex-row` en la página).

[[PENDIENTE: decisión de diseño y por qué — pedir una frase libre y un tope de 1 a 20, en vez de filtros por tipo.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/graph` Grafo — CU-03

**Propósito.** Ver las notas conectadas a una nota semilla.

**Elementos.** «Grafo», «cómo se conecta lo que sabes», identificador (obligatorio), alcance «Un paso», «Dos pasos» o «Tres pasos», botón «Explorar», insignias Memoria / Pensamiento / Agente / Actividad, lienzo Cytoscape y el mismo panel de detalle.

**Estados.**

| Estado | Qué se ve |
|---|---|
| Vacío | «Todavía no hay un grafo». «Pega el identificador de una nota. Lo encuentras al abrir un resultado en Buscar.» |
| Cargando | Botón «Cargando…» y esqueleto sobre el lienzo (`aria-busy`). |
| Error | Aviso de abajo. |
| Éxito | El grafo. Elegir un nodo abre el panel. |

**Mensajes de error.** El `detail`, o «No se pudo cargar el grafo.», más « Revisa la conexión y vuelve a intentarlo.» Campo vacío: «Escribe el identificador de una nota.» El panel repite el error de nodo de Buscar.

**Accesibilidad y responsive.** Hay un texto solo para lector de pantalla: «Grafo con las notas conectadas. Elige un nodo para leer su detalle en el panel.» El lienzo mide al menos 420 px. Formulario en columna y, desde `sm`, en fila. Panel al lado desde `lg`.

[[PENDIENTE: decisión de diseño y por qué — el grafo no se abre solo: hace falta pegar un identificador que salió de Buscar.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/timeline` Línea de tiempo — CU-03

**Propósito.** Ver las versiones de una nota y el estado en un momento (as-of).

**Elementos.** «Línea de tiempo», «lo que pensabas en cada momento», identificador, «Cargar», lista «Versiones» y la sección «En ese momento» con el control «Momento» (`input type="range"`).

**Estados.**

| Estado | Qué se ve |
|---|---|
| Vacío | «Todavía no hay una línea de tiempo». |
| Cargando | Botón «Cargando…» y tres esqueletos. |
| Sin versiones | «Esta nota no tiene versiones.» |
| Antes de existir | «En ese momento esta nota todavía no existía.» y «Ir a hoy». |
| Error | Aviso de abajo. |
| Éxito | Versiones `vN · título` y la tarjeta del momento, con relaciones si las hay. |

**Mensajes de error.** El `detail`, o «No se pudo cargar el historial.», o «No se pudo viajar en el tiempo.», más « Revisa la conexión y vuelve a intentarlo.» Campo vacío: «Escribe el identificador de una nota.»

**Accesibilidad y responsive.** El rango expone `aria-valuetext` con la fecha local. `min-h-12` en el control. Botón a ancho completo por debajo de `sm`. La demo del objetivo del TT trae tres versiones; el mes va en el texto porque la API no fecha hacia atrás (`docs/demo/guia-demo.md`).

[[PENDIENTE: decisión de diseño y por qué — un control continuo de tiempo sobre versiones que, en la demo, quedan a segundos de distancia.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/explain` Razonamiento — CU-04

**Propósito.** Mostrar la evidencia y los episodios de un recuerdo, o la narrativa y los pasos de un episodio.

**Elementos.** «Razonamiento», «de dónde sale cada conclusión», selector «Qué explicar» (Un recuerdo / Un episodio), identificador, botón «Explicar». Resultado de nodo: título, contenido, «Evidencia de respaldo», «Episodios que lo produjeron o citaron». Resultado de episodio: «Narrativa» numerada y «Pasos» (Plan, Ejecución, Revisión, Replanteo, Conclusión; insignia Aprobado o Rechazado).

**Estados.**

| Estado | Qué se ve |
|---|---|
| Vacío de evidencia | «No hay evidencia registrada.» |
| Vacío de episodios | «No hay episodios asociados.» |
| Vacío de narrativa | «Este episodio no tiene narrativa.» |
| Vacío de pasos | «Este episodio no tiene pasos.» |
| Cargando | «Buscando la explicación. Espera un momento.» o, al suspender el formulario, «Cargando el formulario. Espera un momento.» El botón dice «Explicando…». |
| Error | El aviso, sin la cola «Revisa la conexión…» que sí usan Buscar y Grafo. |
| Éxito | Ficha, árboles de evidencia o pasos. |

**Mensajes de error.** El `detail` seguido de «Revisa el identificador e inténtalo de nuevo.» Si no es `ApiError` con `detail`, solo «Revisa el identificador e inténtalo de nuevo.»

**Accesibilidad y responsive.** `aria-live="polite"` en la carga. Los vacíos devuelven el foco al identificador. El título del resultado parte línea (`break` no hace falta: `min-w-0`). Separación de bloques `mt-16` y `md:mt-24`.

[[PENDIENTE: decisión de diseño y por qué — un solo formulario con dos modos (recuerdo o episodio) en vez de dos pantallas.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/cognitive` Siete preguntas — CU-04

**Propósito.** Consultar la memoria con las siete preguntas fijas.

**Elementos.** Título «Siete preguntas». Siete pestañas: «En una fecha», «Ideas similares», «Decisiones», «Respaldo», «Contradicciones», «Patrones», «Conclusión». Preguntas visibles: «¿Qué pensaba en una fecha sobre un tema?», «¿Qué ideas similares tuve antes?», «¿Qué decisiones tomé y por qué?», «¿Qué respalda esta recomendación?», «¿Qué contradicciones hay en lo que sé?», «¿Qué patrones aparecen en mi forma de pensar?», «¿Cómo llegué a esta conclusión?». La séptima no consulta: explica que la respuesta está en Razonamiento y enlaza «Ir a razonamiento».

**Estados.** Cada consulta tiene botón «Preguntar» o «Analizar» que pasa a «Consultando…» o «Analizando…», esqueleto, error, y vacíos: «No hay recuerdos de ese momento.», «No hay ideas parecidas.», «No hay decisiones sobre ese tema.», «No hay respaldo registrado.», «No hay contradicciones para este tema.», «Todavía no hay un patrón visible.»

**Mensajes de error.** El `detail` seguido de «Revisa los datos e inténtalo de nuevo.», o solo esa frase.

**Accesibilidad y responsive.** `role="tablist"` con flechas, Inicio y Fin. Paneles `role="tabpanel"`. Pestañas en 1 columna, 2 desde `sm` y 4 desde `lg`, cada una `min-h-28`. Placeholders: «Por ejemplo, trabajo», «Cópialo desde Búsqueda», «Por ejemplo, mudanza», «Por ejemplo, salud».

[[PENDIENTE: decisión de diseño y por qué — la séptima pregunta no calcula nada aquí y manda a `/explain`.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/contradictions` Contradicciones — CU-04

**Propósito.** Revisar lo guardado hace poco o buscar un par por tema.

**Elementos.** «Contradicciones», «donde tu memoria no cuadra», bloque «Revisar lo reciente» con «Revisar ahora», y «Buscar por tema» (placeholder «Por ejemplo, sueño o trabajo»).

**Estados.**

| Estado | Qué se ve |
|---|---|
| Reciente, cargando | «Revisando tu memoria. Espera un momento.» Botón «Revisando…». |
| Reciente, éxito | «N recuerdos revisados. M contradicciones nuevas.» Si hay nuevas: «Búscalas por tema para verlas.» |
| Tema, cargando | «Buscando contradicciones. Espera un momento.» Botón «Buscando…». |
| Tema, vacío | «No hay contradicciones para este tema.» |
| Error | Avisos separados para el barrido y para la búsqueda. |

**Mensajes de error.** Barrido: `detail` + «Inténtalo de nuevo en un momento.», o solo esa frase. Búsqueda: `detail` + «Revisa el tema e inténtalo de nuevo.», o solo esa frase.

**Accesibilidad y responsive.** El formulario de tema se llama «Buscar contradicciones por tema». Apila los campos y, desde `sm`, los pone en fila. La demo tiene dos pares: la fecha de TT1 (12 de diciembre contra el 8 al 10) y el protocolo de dataset propio contra preentrenar con RDD2022 (`scripts/demo_escom.py`, `CONTRADICTIONS`).

[[PENDIENTE: decisión de diseño y por qué — dos acciones en la misma pantalla (barrer lo reciente y buscar por tema).]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/routines` Rutinas — CU-05

**Propósito.** Ver, crear, activar, pausar, archivar y ejecutar rutinas. Las que propone el asistente nacen en `pending_activation` y no corren hasta «Activar».

**Elementos.** «Rutinas», «lo que el agente hace por ti cada cierto tiempo», «Nueva rutina». Formulario: Título (máximo 120), «Qué debe hacer» (máximo 4000), «Cuándo» con «Cada día a las 9:00», «Cada lunes a las 9:00», «Cada domingo a las 20:00», «El día 1 de cada mes a las 9:00» y «Personalizado» (cinco campos cron; ejemplo «30 18 * * 5»). Lista «Esperan tu visto bueno» y las ya propias, con Activar, Pausar, Archivar, Ejecutar ahora y el historial de ejecuciones.

**Estados.**

| Estado | Qué se ve |
|---|---|
| Cargando | «Cargando rutinas.» (solo lector de pantalla) y dos esqueletos. Ejecuciones: «Cargando ejecuciones.» |
| Vacío | «Todavía no hay rutinas.» y el texto que sugiere pedírsela al asistente o crearla aquí. |
| Error | Aviso de carga, de tarjeta o de campo, más «Reintentar» en la carga. |
| Éxito | «Rutina creada», «Rutina activada.», «Rutina en pausa.», «Rutina archivada.», «Se pidió ejecutarla ahora. El resultado aparecerá en las ejecuciones.» |
| Confirmar | «¿Archivar esta rutina? Dejará de correr y no aparecerá en la lista.» con Archivar y Cancelar. |

**Mensajes de error.** Carga: el texto del Gateway, o «No se pudieron cargar las rutinas. Revisa la conexión e inténtalo de nuevo.» Acción: «No se pudo completar la acción. Inténtalo de nuevo.» Ejecutar: «No se pudo ejecutar la rutina. Inténtalo de nuevo.» Crear, en el cliente: «Escribe un título.», «El título admite hasta 120 caracteres.», «Escribe qué debe hacer el agente.», «Ese texto admite hasta 4000 caracteres.», «Elige cuándo debe correr.», «Escribe la expresión cron.», «Hacen falta cinco campos separados por espacios. Por ejemplo, 30 18 * * 5.» Si el 422 trae el inglés de validación, se traduce a «Escribe un título.», «Escribe qué debe hacer el agente.» o «Escribe una expresión de cinco campos. Por ejemplo, 0 9 * * 1.» Fallo de red al crear: «No se pudo crear la rutina. Revisa la conexión e inténtalo de nuevo.» Otro 422: «No se pudo crear la rutina. Revisa los datos e inténtalo de nuevo.» Una ejecución sin texto: «Esta ejecución no dejó texto.» Estados de corrida: «En curso», «Completada», «Con un problema».

**Accesibilidad y responsive.** El formulario usa `noValidate`, `aria-invalid` y `aria-describedby`; el primer error recibe el foco. Los radios de horario están ocultos con `sr-only` y el foco dibuja el contorno en la pastilla. Hay aviso de frecuencia («Este horario corre muy seguido…»). La demo crea «Resumen del domingo: pendientes de la semana» (`0 20 * * 0`) y «Repaso antes del parcial de Redes Neuronales» (`0 21 3 12 *`), zona `America/Mexico_City`.

[[PENDIENTE: decisión de diseño y por qué — archivar pide confirmación y activar no.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/approvals` Aprobaciones — CU-05

**Propósito.** Confirmar o rechazar una acción que el agente dejó en `pending`.

**Elementos.** «Aprobaciones», «Actualizar», tarjeta con `capability_name`, fecha, tabla de parámetros, episodio y paso, botones «Aprobar» y «Rechazar».

**Estados.**

| Estado | Qué se ve |
|---|---|
| Cargando | «Cargando lo que espera tu aprobación. Espera un momento.» |
| Vacío | «No hay nada esperando tu aprobación.» |
| Resolviendo | «Guardando…» en el botón elegido. |
| Éxito | «Aprobada» o «Rechazada» en la lista de ya resueltas. |
| Error | Aviso arriba del contenido. |

**Mensajes de error.** Carga: `detail` + «Actualiza la lista e inténtalo de nuevo.», o solo la frase. Resolver: `detail` + «Inténtalo de nuevo.», o solo «Inténtalo de nuevo.» Parámetros vacíos: «Esta acción no lleva parámetros.» Valor nulo en la tabla: «—».

**Accesibilidad y responsive.** La tabla está en una región con nombre «Parámetros de la acción», enfocable, con scroll horizontal si no cabe. Los botones pasan a la línea siguiente (`flex-wrap`). Tras cargar la demo esta pantalla queda vacía: el script no inserta aprobaciones.

[[PENDIENTE: decisión de diseño y por qué — Aprobar y Rechazar en la misma tarjeta, sin paso de confirmación.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/capture` Capturar — CU-02

**Propósito.** Guardar texto y, si viene, una imagen, un audio o un PDF. Sin red, encolar.

**Elementos.** «Capturar», «una idea, un archivo, una nota de voz», descripción «Escribe una nota o adjunta una foto, un PDF o un audio. Sin conexión, se envía cuando vuelva la red.», campo Nota, campo Archivo, «Guardar». Cola: «N captura(s) esperando conexión para sincronizar.» y «Reintentar ahora».

**Estados.**

| Estado | Qué se ve |
|---|---|
| Cargando | «Cargando el formulario» (oculto salvo para lector de pantalla) y tres esqueletos, mientras espera la query. |
| Vacío | Textarea en blanco. «Guardar» deshabilitado. |
| Enviando | «Guardando…». |
| Éxito en línea | «Capturado (id » + 8 caracteres + «…). Se procesará en segundo plano.» (`role="status"`, color de éxito). |
| Éxito en cola | «Sin conexión: la captura se guardó y se enviará sola en cuanto vuelva la red.» Al sincronizar: «Se sincronizaron N captura(s) pendiente(s).» |
| Error | Aviso de abajo. El fallo de red no usa este estado. |
| Compartido | «Adjunto compartido: » + el tipo del archivo. |

**Mensajes de error.** El `detail`, o «No se pudo capturar.», más « Revisa la conexión y vuelve a intentarlo.» Archivo no transcribible: «Este tipo de archivo no se transcribe solo. Añade una nota en el texto. Si llega vacío, se descarta.»

**Accesibilidad y responsive.** Columna `max-w-[40rem]` centrada. Labels visibles en Nota y Archivo. El aviso de cola es `role="status"`. En `sm` la cola pasa a fila. Es la `start_url` de la PWA (`dashboard/src/app/manifest.ts`).

[[PENDIENTE: decisión de diseño y por qué — un solo campo de texto más un archivo, sin elegir el tipo cognitivo en el formulario.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### `/diagrams` Diagramas — fuera de CU-01 a CU-05

**Propósito.** Recorrer el catálogo. Setenta y ocho diagramas en ocho familias; el plan marca 64 generados, 11 existentes y 3 que no aplican (`plan/09-agente-y-consola.md`, F8-T7).

**Elementos.** «Diagramas», «cómo está hecho MindOS», «Camino a producción», «C4 interactivo», contadores Generados / Existentes / No aplican, familias, ficha del diagrama elegido (`?d=`) y visor.

**Estados.** Carga: «Cargando los diagramas.» y esqueletos. Vacíos: «No hay diagramas generados para revisar.» y «El catálogo todavía no tiene diagramas.»

**Mensajes de error.** «No se pudo mostrar la imagen de este diagrama.» «Este diagrama no tiene una imagen para mostrar.» «Este diagrama tiene un error de sintaxis y no se pudo dibujar.» Al copiar: «Copiado» o «No se pudo copiar».

**Accesibilidad y responsive.** El error de sintaxis incluye un desplegable «Detalle técnico del error». Las tablas del visor parten palabras (`break-words`). Hay scroll horizontal en el Mermaid cuando no cabe.

[[PENDIENTE: decisión de diseño y por qué — el catálogo vive dentro de la consola autenticada. Decidir si entra en algún CU o se documenta aparte.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

### Barra de sesión, sobre todas las privadas

No es una ruta. Si `getAssistantStatus()` devuelve `provider === "demo"`, encima del menú: «Modo demostración: el asistente busca en tu memoria pero no razona hasta que configures ANTHROPIC_API_KEY.» Si el servicio no responde, la barra no dice nada; cada vista muestra el suyo (`TopNav.tsx`).

[[PENDIENTE: decisión de diseño y por qué — anunciar el modo demostración en todas las pantallas y no solo en el asistente.]]

[[PENDIENTE: ¿qué cambiarías de esta decisión?]]

## Referencias

- Karl Wiegers y Joy Beatty, *Software Requirements*, especificación de la interfaz de usuario. [[PENDIENTE: edición, capítulo y páginas que pide el curso]]
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, como marco de las relaciones de contraste anotadas en `globals.css`. [[PENDIENTE: confirmar si el curso pide WCAG o solo la descripción de la GUI]]
- Archivos del repositorio en los que se basa: `plan/09-agente-y-consola.md`, `dashboard/src/app/globals.css`, `dashboard/src/app/layout.tsx`, `dashboard/src/components/ui.tsx`, `dashboard/src/components/TopNav.tsx`, `dashboard/src/components/ErrorBanner.tsx`, `dashboard/src/components/NodeDetailPanel.tsx`, `dashboard/src/components/assistant/Composer.tsx`, `dashboard/src/components/assistant/AnswerProse.tsx`, `dashboard/src/components/assistant/Marginalia.tsx`, `dashboard/src/components/diagrams/DiagramViewer.tsx`, `dashboard/src/components/diagrams/MermaidDiagram.tsx`, `dashboard/src/app/page.tsx`, `dashboard/src/app/login/page.tsx`, `dashboard/src/app/produccion/page.tsx`, `dashboard/src/app/(dashboard)/inicio/page.tsx`, `dashboard/src/app/(dashboard)/assistant/page.tsx`, `dashboard/src/app/(dashboard)/search/page.tsx`, `dashboard/src/app/(dashboard)/graph/page.tsx`, `dashboard/src/app/(dashboard)/timeline/page.tsx`, `dashboard/src/app/(dashboard)/explain/page.tsx`, `dashboard/src/app/(dashboard)/cognitive/page.tsx`, `dashboard/src/app/(dashboard)/contradictions/page.tsx`, `dashboard/src/app/(dashboard)/routines/page.tsx`, `dashboard/src/app/(dashboard)/approvals/page.tsx`, `dashboard/src/app/(dashboard)/capture/page.tsx`, `dashboard/src/app/(dashboard)/diagrams/page.tsx`, `dashboard/src/lib/routines-client.ts`, `dashboard/src/lib/assistant-client.ts`, `gateway/src/main.py`, `docs/uml/src/comportamiento/casos-de-uso-captura.puml`, `docs/uml/src/comportamiento/casos-de-uso-consulta.puml`, `scripts/demo_escom.py`.

## Uso de IA

| Pregunta | Respuesta |
|---|---|
| ¿Qué herramienta se usó? | [[PENDIENTE: herramienta y modelo]] |
| ¿Para qué? | Generar la estructura y un primer borrador a partir del código y la documentación del repositorio. |
| ¿Qué cambió el equipo? | [[PENDIENTE: qué partes reescribiste, qué estaba mal o faltaba, qué decidiste distinto]] |
| ¿Quién lo revisó? | [[PENDIENTE: responsable]] lo reescribió; [[PENDIENTE: otra persona]] lo revisó. |
| ¿Qué partes son 100 % del equipo? | [[PENDIENTE]] |
