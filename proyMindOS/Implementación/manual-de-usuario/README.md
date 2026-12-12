# Manual de usuario

| Campo | Valor |
|---|---|
| Proyecto | MindOS |
| Equipo | Zero Tokens (Grupo 4BV1, ESCOM-IPN) |
| Disciplina | Implementación |
| Responsable | Equipo Zero Tokens (Jennifer, Diego, Aldo e Israel) |
| Revisó | Equipo Zero Tokens |

## Carátula de versiones

| Versión | Fecha | Autor | Descripción del cambio |
|---|---|---|---|
| 0.1 | 01/12/2026 | Equipo Zero Tokens | Primer borrador asistido con IA a partir de las pantallas y scripts del repositorio. |
| 1.0 | 10/12/2026 | Equipo Zero Tokens | Validación de pasos y capturas contra la consola con `demo_escom.py`. |
| 1.1 | 11/12/2026 | Israel Arguello Ruelas | Sincronización de fecha y resultados de pruebas finales de la entrega. |
## Contenido

Este manual explica cómo usar MindOS paso a paso. Está en cuatro partes, cada una a cargo de un integrante según su rol:

<!-- word-table: caption=Partes del manual; widths=1.4,11.6,3.0 -->
| Parte | Tema | Responsable |
|---|---|---|
| A | Primeros pasos: entrar, la portada, el menú, la guía interactiva y capturar. | Jennifer |
| B | Consultar la memoria: buscar, grafo, línea de tiempo, contradicciones, razonamiento, siete preguntas y el asistente. | Diego |
| C | Casos de punta a punta: qué me falta, recuérdame algo, por qué decidí, qué pensaba antes, capturar desde el celular y aprobar acciones. | Aldo |
| D | Instalación, arranque, Telegram, MCP, pruebas y solución de problemas. | Israel |

Las capturas son de la consola con la memoria de demostración cargada: la de Damián, un estudiante de 7.º semestre de la ESCOM con el Trabajo Terminal (detección de baches), el parcial de Redes Neuronales, el proyecto final de PLN, la beca y el servicio social.

### Parte A. Primeros pasos

*Responsable: Jennifer.*

#### A.1 Qué necesitas

- Un navegador actual (Chrome, Edge o Firefox). La consola también funciona en el celular como aplicación web.
- Que MindOS esté corriendo. Para la materia corre en una laptop; cómo levantarlo está en la parte D.
- El usuario y la contraseña. MindOS es de una sola persona: no hay registro ni varias cuentas.

> **Nota.** La consola publicada en https://mindos-five.vercel.app es una vista previa: deja ver la portada y el camino a producción, pero no deja entrar porque no hay un servidor público. Para usar MindOS hay que correrlo en una computadora (parte D).

#### A.2 Entrar

1. Abre la dirección de la consola. En la laptop de la demo es http://localhost:3000.
2. Si no hay sesión, la consola te lleva sola a **Entrar**.
3. Escribe tu **Usuario** y tu **Contraseña**. En el arranque local de desarrollo son `admin` y `mindos-dev`.
4. Pulsa **Entrar**. Mientras valida, el botón dice «Entrando…».
5. Si los datos son correctos, llegas a **Inicio**. La sesión dura 24 horas; después vuelve a pedir la contraseña.

![Pantalla Entrar.](capturas/01-login.png "max_h=10")

<!-- word-table: caption=Mensajes al entrar; widths=5.5,4.5,6 -->
| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| «Usuario o contraseña incorrectos.» | Alguno de los dos datos no coincide. | Revisa mayúsculas y vuelve a escribir la contraseña. |
| «No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.» | La consola no encuentra los servicios. | Revisa que la terminal de `dev_stack.py` siga abierta (parte D). |
| «Esta es una vista previa de la consola.» | Estás en la versión publicada en Vercel. | Usa la consola de la laptop. |

<!-- SOLO_COMPLETO_INICIO -->

#### A.3 La portada (Inicio)

Inicio resume tu memoria y lo que ha hecho el agente. De arriba a abajo:

1. **La banda oscura** con el título «Todo lo que sabes, con su porqué.» y dos botones: **Preguntar** (abre el asistente) y **Capturar algo** (abre Capturar).
2. **Las cifras:** nodos en tu memoria y sus versiones, contradicciones encontradas, turnos del asistente con su costo estimado, y lo nuevo de los últimos 30 días.
3. **Qué hay en tu memoria:** barras por tipo (nota, decisión, tarea, aprendizaje, hecho, persona, proyecto…) y por origen (CLI, PDF, WhatsApp, API, audio, imagen, web). **Ver como tabla** muestra los números exactos.
4. **Actividad de los últimos 30 días:** una barra por día con lo que se capturó.
5. **El agente** y **Pensamiento reciente:** las últimas decisiones y aprendizajes, con un enlace a su razonamiento.

![Inicio: la banda con los botones y las cifras.](capturas/02-inicio.png "max_h=10")

![Inicio: qué hay en la memoria y la actividad de 30 días.](capturas/03-inicio-cifras.png "max_h=10")

> **Nota.** Si la memoria está vacía, Inicio dice «Tu memoria está vacía» y ofrece «Capturar la primera nota». En el arranque local pasa cada vez que se reinician los servicios: hay que volver a cargar la demo (parte D).

#### A.4 El menú

El menú de arriba agrupa la consola por lo que vienes a hacer:

<!-- word-table: caption=Menú de la consola; widths=2.8,6.2,7 -->
| Menú | Opciones | Para qué |
|---|---|---|
| Inicio | — | La portada. |
| Asistente | — | Conversar con tu memoria y con la web (parte B.7). |
| Memoria | Buscar · Grafo · Línea de tiempo · Capturar | Encontrar, ver conexiones, ver versiones y guardar. |
| Pensamiento | Razonamiento · Siete preguntas · Contradicciones | Ver por qué se decidió algo y dónde te contradices. |
| Agentes | Rutinas · Aprobaciones | Lo que el agente hace solo y lo que espera tu visto bueno. |
| Diagramas | — | Los diagramas de este documento, por fase. |

A la derecha están **Capturar** y **Preguntar**, que llevan directo a esas pantallas, y un círculo con las iniciales del usuario: ahí está **Cerrar sesión**. En el celular el menú se abre con el botón de la esquina y se cierra con **Cerrar menú** o con la tecla Escape.

![Diagramas: los de este documento, con sus filtros por fase.](capturas/16-diagramas.png "max_h=10")

La página **Producción** (http://localhost:3000/produccion, también pública en Vercel) explica cómo quedaría MindOS en un servidor: las etapas y cuáles están en curso o pendientes. El botón **Entrar** lleva a la pantalla de inicio de sesión.

![Producción: el camino de la PC al servidor.](capturas/17-produccion.png "max_h=10")

#### A.5 La guía interactiva

Para presentar MindOS hay una guía que lleva el recorrido paso a paso. Se abre agregando `?guia=1` a la dirección de Inicio: http://localhost:3000/inicio?guia=1.

1. El panel aparece abajo a la derecha con el número de paso («Guía · paso 1 de 12»).
2. Cada paso dice qué hacer y, en ámbar, **Di esto**: la frase para el público.
3. **Siguiente** y **Anterior** (o las flechas ← →, o un control de presentación) abren cada vista ya preparada: la búsqueda hecha, la nota abierta, el grafo dibujado, la pregunta escrita.
4. Un aro morado marca en pantalla lo que hay que señalar.
5. **Ocultar** deja el panel como una píldora en la esquina; **Cerrar** lo quita. `?guia=0` también lo cierra.
6. Si te sales de la vista de un paso, el panel dice «Saliste de la vista de este paso» y ofrece **Volver a ella**.

![La guía interactiva en el paso 1.](capturas/14-guia.png "max_h=10")

> **Nota.** La guía no envía nada por ti: la pregunta del asistente y la nota de Capturar quedan escritas y las envías tú, para que el público vea el clic. Recuerda el paso aunque recargues la página.

<!-- SOLO_COMPLETO_FIN -->

#### A.6 Capturar una nota, foto, PDF o audio

1. Pulsa **Capturar** (arriba a la derecha) o ve a **Memoria → Capturar**.
2. En **Nota** escribe la idea tal como te llegó. Ejemplo: «La Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos de 2023 en adelante».
3. Si quieres, en **Archivo** adjunta una foto, un PDF o un audio. MindOS saca el texto (lectura de la imagen o transcripción del audio) y lo guarda con la nota.
4. Pulsa **Guardar**.
5. Aparece «Capturado (id …). Se procesará en segundo plano.». En unos segundos ya sale en **Buscar**.

![Capturar, después de guardar una nota.](capturas/11-capturar.png "max_h=10")

<!-- word-table: caption=Casos especiales al capturar; widths=5,11 -->
| Situación | Qué pasa |
|---|---|
| Sin internet | La nota se queda en una cola del navegador y se envía sola cuando vuelve la conexión. El aviso lo dice. |
| La nota es casi igual a otra (92 % o más) | Se guarda y queda enlazada a la original como casi duplicado; no se pierde ninguna. |
| Archivo de más de 10 MiB | Se rechaza. Divide el archivo o captura solo la parte importante. |
| Adjunto sin texto y sin nota | No se crea nada, porque no hay qué guardar. |

> **Nota.** MindOS nunca borra lo capturado. Si algo ya no sirve, se archiva: deja de salir en la búsqueda pero sigue en el historial y se puede restaurar.

### Parte B. Consultar la memoria

*Responsable: Diego.*

#### B.1 Buscar

1. Ve a **Memoria → Buscar**.
2. En **Qué buscas** escribe unas palabras o una frase. Ejemplos de la demo: `examen redes neuronales`, `baches noche charcos`, `beca`.
3. En **Cuántos** elige cuántos resultados quieres (de 1 a 20).
4. Pulsa **Buscar**.
5. Cada resultado trae su título, su tipo (nota, idea, observación, pregunta…), un resumen y cuatro datos: **coincidencia** (qué tanto se parece a lo que buscaste), **confianza**, **importancia** y estado.

![Buscar: resultados para «examen redes neuronales».](capturas/04-buscar.png "max_h=10")

Para ver el detalle, haz clic en un resultado. Se abre un panel a la derecha con:

- **El identificador **del objeto (se copia para usarlo en Grafo, Línea de tiempo o Razonamiento).
- **Versiones: **cada versión con su fecha, autor, confianza e importancia.
- **Procedencia: **de dónde vino cada versión. En la demo, «baches noche charcos» vino del grupo de WhatsApp del TT.
- **Ver cómo llegué a esto: **abre el razonamiento del objeto.

<!-- SOLO_COMPLETO_INICIO -->

![Buscar con el panel de detalle abierto.](capturas/05-buscar-detalle.png "max_h=10")

> **Nota.** En el arranque local la búsqueda es por palabras compartidas, no por sinónimos: usa palabras que aparezcan en la nota. Con Ollama encendido y `EMBEDDING_PROVIDER=ollama` pasa a buscar por significado.

#### B.2 Grafo

1. Copia el identificador de un objeto desde Buscar (por ejemplo, «Trabajo Terminal: detección de baches…»).
2. Ve a **Memoria → Grafo** y pégalo en **Identificador**.
3. En **Alcance** elige **Un paso** (solo vecinos directos) o **Dos pasos** (vecinos de los vecinos).
4. Pulsa **Explorar**.
5. Cada nodo es un objeto; el color dice su familia (**Memoria**, **Pensamiento**, **Agente**, **Actividad**). Las líneas son relaciones con tipo: responde, respalda, decide…

![Grafo a dos pasos alrededor del Trabajo Terminal.](capturas/06-grafo.png "max_h=10")

#### B.3 Línea de tiempo

1. En Buscar, busca `objetivo trabajo terminal` y copia el identificador de «Objetivo general del Trabajo Terminal».
2. Ve a **Memoria → Línea de tiempo**, pégalo en **Identificador** y pulsa **Cargar**.
3. Aparecen sus **Versiones** en orden. En la demo son tres: una app genérica (agosto), video propio de la CDMX (septiembre) y tiempo real preentrenando con RDD2022 (noviembre).
4. Mueve el control de fecha para ver qué decía la memoria en un momento dado («as-of»).

![Línea de tiempo con las tres versiones del objetivo del TT.](capturas/07-timeline.png "max_h=10")

> **Nota.** Las tres versiones de la demo quedaron guardadas con segundos de diferencia, porque la API no deja fechar hacia atrás. El mes de cada una va escrito en su texto.

#### B.4 Contradicciones

1. Ve a **Pensamiento → Contradicciones**.
2. **Revisar lo reciente → Revisar ahora** compara lo que guardaste hace poco con lo que ya había.
3. En **Buscar por tema** escribe un tema (por ejemplo `TT1 diciembre` o `protocolo dataset`) y pulsa **Buscar**.
4. Cada tarjeta muestra las dos afirmaciones enfrentadas, la confianza de cada una y la explicación de cuál pesa más.

![Contradicciones: la fecha de TT1 y el protocolo contra una decisión posterior.](capturas/08-contradicciones.png "max_h=13")

En la demo salen dos: el grupo de WhatsApp dice que la evaluación de TT1 es el 12 de diciembre y el correo oficial de la CATT dice del 8 al 10 (gana el oficial, confianza 0.95 contra 0.6); y el protocolo registrado promete un dataset 100 % propio, pero en noviembre se decidió preentrenar con RDD2022.

> **Nota.** Solo los hechos y las hipótesis pueden contradecirse. Una idea o una nota no generan contradicciones.

#### B.5 Razonamiento: por qué se decidió algo

1. Ve a **Pensamiento → Razonamiento**. También se llega desde **Ver cómo llegué a esto** en Buscar o desde **Pensamiento reciente** en Inicio.
2. Pega el identificador del nodo (en la demo, «Decisión: YOLOv8s como detector del TT») y pulsa **Explicar**.
3. Arriba sale la decisión con su motivo (23 FPS contra 4 FPS; solo 3 puntos de mAP de diferencia).
4. **Evidencia de respaldo** lista las pruebas y fichas que la sostienen.
5. **Episodios que lo produjeron o citaron** muestra los pasos del agente: planear, buscar, revisar y concluir.

![Razonamiento de la decisión YOLOv8s.](capturas/09-razonamiento.png "max_h=14")

#### B.6 Siete preguntas

**Pensamiento → Siete preguntas** tiene una tarjeta por cada pregunta que la memoria sabe contestar:

<!-- word-table: caption=Las siete preguntas; widths=4,12 -->
| Tarjeta | Pregunta que contesta |
|---|---|
| 1 En una fecha | ¿Qué pensaba en una fecha sobre un tema? |
| 2 Ideas similares | ¿Qué otras ideas se parecen a esta? |
| 3 Decisiones | ¿Qué decidí sobre un tema y por qué? |
| 4 Respaldo | ¿Qué evidencia sostiene esto? |
| 5 Contradicciones | ¿Dónde me contradigo? |
| 6 Patrones | ¿Qué se repite en lo que guardo? |
| 7 Conclusión | ¿Cómo llegué a esta conclusión? |

1. Elige una tarjeta. Por ejemplo **1 En una fecha**.
2. Llena sus campos: en este caso **Tema** (`trabajo terminal`) y **Fecha y hora** (antes de la asesoría de noviembre).
3. Pulsa **Preguntar**. La respuesta sale de la memoria tal como estaba en esa fecha.

![Siete preguntas, con la tarjeta «En una fecha».](capturas/15-siete-preguntas.png "max_h=10")

<!-- SOLO_COMPLETO_FIN -->

#### B.7 El asistente

1. Pulsa **Preguntar** o ve a **Asistente**.
2. Escribe en «Pregunta a tu memoria o dicta una nota». **Enter** envía; **Mayús + Enter** hace un salto de línea.
3. La respuesta aparece mientras se escribe. Las frases subrayadas son enlaces a la nota de donde salió el dato.
4. En el margen derecho, **De tu memoria** lista las notas que usó y **Qué consultó** las herramientas que llamó. Si buscó en internet, aparece **De la web** con cada fuente.
5. Para empezar otro tema, pulsa **Conversación nueva**. La anterior se guarda.

![El asistente respondiendo qué hay que entregar antes del 10 de diciembre.](capturas/10-asistente.png "max_h=10")

Preguntas que funcionan bien con la demo:

- «¿Qué tengo que entregar antes del 10 de diciembre?»
- «Hazme tres preguntas tipo examen con lo que entra en el parcial de Redes Neuronales.»
- «¿Por qué elegimos YOLOv8s y qué riesgo queda pendiente?»
- «¿Me conviene más la maestría en el CIC o trabajar? Usa lo que tengo anotado.»
- «Anota esto: …» para que guarde algo en la memoria.

<!-- SOLO_COMPLETO_INICIO -->

##### Investigar en la web

1. Pídele algo que no esté en tu memoria, con el detalle que necesites. Ejemplo: «Busca tres artículos de 2023 en adelante sobre detección de baches con YOLO para mi sección de trabajos relacionados. Dame título, año y enlace de cada uno».
2. El asistente busca, lee las fuentes y responde con la lista y sus enlaces.
3. En el margen aparece **De la web** con cada sitio consultado.
4. Si te sirve, pídele «Guárdalo en mi memoria» para que quede como nota con su origen web.

![La pregunta de investigación escrita en el asistente.](capturas/v-asistente-web-pregunta.png "max_h=9")

![La respuesta con los artículos y el margen «De la web».](capturas/v-asistente-web.png "max_h=9")

> **Cuidado.** Cada respuesta del asistente usa la API de Claude y cuesta unos centavos de dólar; la portada lleva la cuenta en «Turnos del asistente». Sin la clave de la API, el asistente contesta en «modo demostración».

<!-- SOLO_COMPLETO_FIN -->

### Parte C. Casos de punta a punta

*Responsable: Aldo.*

Esta parte junta las pantallas de las partes A y B en tareas completas, como las haría un estudiante a fin de semestre. Cada caso dice qué quieres lograr, los pasos y cómo sabes que salió bien.

<!-- SOLO_COMPLETO_INICIO -->

#### C.1 «¿Qué me falta para el TT1?»

*Objetivo: saber qué falta entregar y si hay fechas que no cuadran.*

1. Abre **Asistente** y pregunta: «¿Qué me falta para el TT1?».
2. Lee la respuesta: dice qué falta del documento (capítulo de resultados preliminares, firma de la Dra. Ríos) y de la presentación de 15 minutos.
3. Abre las notas citadas en el margen para comprobar de dónde salió cada punto.
4. Si la respuesta menciona una fecha en conflicto, ve a **Pensamiento → Contradicciones**, busca `TT1 diciembre` y revisa cuál fuente pesa más.

Sale bien si: cada punto de la respuesta tiene una nota detrás y la contradicción de fechas aparece con su explicación.

#### C.2 «Recuérdame cada lunes qué tengo que entregar»

*Objetivo: que el agente trabaje solo a una hora fija, pero solo cuando tú lo apruebes.*

1. En **Asistente** escribe: «Recuérdame cada lunes a las 8 de la mañana qué tengo que entregar esa semana».
2. El asistente responde que creó la rutina «Resumen semanal de entregas», con su horario y la zona horaria, y aclara: «Todavía no está activa». Aparece la etiqueta **Rutina propuesta** y el enlace **Revisarla en Rutinas**.
3. Ve a **Agentes → Rutinas**. En **Esperan tu visto bueno** está la rutina con «Propuesta por el asistente», su instrucción completa y el horario «cada lunes a las 08:00».
4. Lee la instrucción. Si estás de acuerdo pulsa **Activar**; si no, **Archivar**.
5. Ya activa, pasa a **Tus rutinas** con su próxima ejecución, la última, el costo hasta ahora y el costo estimado al mes.

![La petición de la rutina en el asistente.](capturas/v-asistente-rutina-pregunta.png "max_h=9")

![El asistente propone la rutina y avisa que no está activa.](capturas/v-asistente-rutina.png "max_h=9")

![Rutinas: la propuesta espera el visto bueno.](capturas/v-rutina-pendiente.png "max_h=9")

![Tus rutinas: horario, próxima ejecución, costo y botones de cada rutina activa.](capturas/v-rutinas-ejecutada.png "max_h=10")

Para ver qué hizo una rutina:

1. En **Tus rutinas**, abre **Ver ejecuciones** en la tarjeta.
2. Cada ejecución trae su fecha, su estado («Completada»), la duración, los tokens y el costo. En la demo, «Resumen del domingo» tardó 8,0 s, usó 917 tokens y costó 0,052 US$.
3. Debajo está el texto que dejó el agente: la lista de la semana y las contradicciones que encontró.

![La ejecución de «Resumen del domingo» con su resultado.](capturas/v-rutina-resultado.png "max_h=9")

<!-- word-table: caption=Botones de una rutina; widths=3.5,12.5 -->
| Botón | Qué hace |
|---|---|
| Ejecutar ahora | La corre en ese momento, sin esperar la hora. Gasta saldo de la API. |
| Pausar | Deja de correr a su hora hasta que la reanudes. |
| Archivar | La quita de la lista. Pregunta antes de hacerlo. |
| Nueva rutina | Crear una rutina a mano: nombre, instrucción y **Cuándo** (horarios comunes u horario personalizado). Las creadas a mano nacen activas. |

> **Nota.** Las rutinas que propone el asistente nunca corren hasta que una persona las activa. Esa es la regla de negocio RN-07 y la prueba el CU-05.

#### C.3 «¿Por qué decidí YOLOv8s?»

1. En **Buscar** escribe `detector baches` y abre «Decisión: YOLOv8s como detector del TT».
2. Pulsa **Ver cómo llegué a esto**.
3. En **Razonamiento** revisa el motivo y la **Evidencia de respaldo** (las dos pruebas y la ficha de YOLOv8).
4. Para ver otras decisiones del mismo tema usa **Pensamiento → Siete preguntas → 3 Decisiones** con el tema `detector baches`. Otras de la demo: `BETO mBERT` (PLN) y `GPU laboratorio Colab`.

Sale bien si: la decisión trae su motivo y al menos una evidencia enlazada.

#### C.4 «¿Qué pensaba antes de la asesoría?»

1. Busca `objetivo trabajo terminal` y copia el identificador del objetivo.
2. En **Línea de tiempo**, carga ese identificador y mueve la fecha a octubre: se ve la versión de septiembre.
3. Otra forma: **Siete preguntas → 1 En una fecha** con el tema `trabajo terminal` y una fecha de octubre.

<!-- SOLO_COMPLETO_FIN -->

#### C.5 Capturar y preguntar desde el celular (Telegram)

Si el canal de Telegram está configurado (parte D.6), el bot de MindOS habla con la misma memoria que la consola. No necesita abrir ningún puerto de la laptop.

1. Abre el chat del bot en Telegram.
2. Escribe una pregunta («¿Qué me falta para el TT1?») o pide que guarde algo («Guarda que la Dra. Ríos pidió…»).
3. El bot contesta con las mismas herramientas y fuentes que el asistente de la consola; las fuentes van al final.
4. `/nueva` empieza otra conversación y `/ayuda` muestra los comandos.
5. Lo que guardes aparece en **Buscar** de la consola con la misma búsqueda.

> **Nota.** Por ahora el bot solo lee texto: a las fotos y notas de voz responde con un aviso. Solo contesta a las cuentas autorizadas; a cualquier otra solo le dice su número de usuario.

<!-- SOLO_COMPLETO_INICIO -->

#### C.6 Aprobar o rechazar una acción del agente

1. Cuando el agente quiere hacer algo delicado, se detiene y deja la acción en **Agentes → Aprobaciones**.
2. Cada acción dice qué quiere hacer el agente y por qué.
3. Pulsa **Aprobar** para que siga o **Rechazar** para cancelarla. **Actualizar** vuelve a consultar la bandeja.
4. Si no hay nada pendiente, la pantalla dice «No hay nada esperando tu aprobación.».

![Aprobaciones sin acciones pendientes.](capturas/13-aprobaciones.png "max_h=8")

<!-- SOLO_COMPLETO_FIN -->

### Parte D. Instalación, operación y solución de problemas

*Responsable: Israel.*

<!-- SOLO_COMPLETO_INICIO -->

#### D.1 Requisitos

<!-- word-table: caption=Requisitos del arranque local; widths=4.2,3.8,8 -->
| Qué | Versión | Para qué |
|---|---|---|
| Git | Cualquiera reciente | Bajar el repositorio. |
| Python | 3.12 o más reciente | Los servicios: Gateway, Memory, Agents, Comms y Telegram. |
| Node.js | 20 o más reciente | La consola (Next.js). |
| Windows con PowerShell | — | Los comandos de este manual son de PowerShell. |
| Docker, PostgreSQL, Redis | No hacen falta | El arranque local guarda todo en memoria. |
| Ollama | Opcional | Búsqueda por significado en vez de por palabras. |

#### D.2 Instalar (una sola vez)

1. Baja el repositorio: `git clone https://github.com/DDamianZR/MindOS.git` y entra con `cd MindOS`.
2. Crea el entorno de Python: `python -m venv .venv` y actívalo con `.venv\Scripts\Activate.ps1`.
3. Instala los paquetes compartidos: `pip install -e ./schemas -e ./common -e ./mcp_server`.
4. Instala los servicios: `pip install -r memory/requirements.txt -r agents/requirements.txt -r gateway/requirements.txt -r comms/requirements.txt -r telegram/requirements.txt`.
5. Instala la consola: `npm --prefix dashboard install`.

#### D.3 Configurar (opcional)

Sin configurar nada, MindOS arranca y el asistente contesta en modo demostración. Para usar Claude:

1. Crea en la raíz del repositorio un archivo `.env` con una sola línea: `ANTHROPIC_API_KEY=` seguida de la clave.
2. No subas el `.env` al repositorio ni compartas la clave por chat o en capturas. El `.gitignore` ya lo excluye.

> **Cuidado.** No copies `.env.example` como `.env` para el arranque local. Ese archivo está pensado para el servidor con PostgreSQL: trae `AGENTS_STORE=postgres`, y el servicio de agentes no arranca sin base de datos.

<!-- word-table: caption=Variables útiles en el arranque local; widths=4.6,7.4,4 -->
| Variable | Para qué | Ejemplo |
|---|---|---|
| ANTHROPIC_API_KEY | Clave de la API de Claude. Sin ella, modo demostración. | (la clave) |
| MINDOS_OWNER_NAME | Tu nombre, para que el asistente sepa con quién habla. | Damián |
| ASSISTANT_EFFORT | Cuánto razona el chat antes de responder. | low, medium o high |
| ROUTINES_TIMEZONE | Zona horaria de las rutinas. | America/Mexico_City |
| TELEGRAM_BOT_TOKEN | Token del bot de Telegram. Vacío = canal apagado. | (el token de @BotFather) |
| TELEGRAM_ALLOWED_USER_IDS | Números de usuario de Telegram que pueden usar el bot, separados por comas. | 123456789 |
| EMBEDDING_PROVIDER | `lexical` (por palabras, el de por defecto en local) u `ollama` (por significado). | ollama |

<!-- SOLO_COMPLETO_FIN -->

#### D.4 Levantar MindOS

Abre tres terminales en la carpeta `MindOS`, con el entorno activado (`.venv\Scripts\Activate.ps1`):

<!-- word-table: caption=Arranque en tres terminales; widths=1.8,6,8.2 -->
| Terminal | Comando | Qué hace |
|---|---|---|
| 1 | `python scripts/dev_stack.py` | Levanta los cuatro servicios (y Telegram si hay token). Déjala abierta. |
| 2 | `npm --prefix dashboard run dev` | Levanta la consola en http://localhost:3000. Déjala abierta. |
| 3 | `python scripts/demo_escom.py` | Carga la memoria de demostración. Tarda 4 o 5 minutos; espera a que termine. |

<!-- word-table: caption=Puertos del arranque local; widths=2.5,13.5 -->
| Puerto | Servicio |
|---|---|
| 3000 | Consola (Next.js) |
| 8000 | Gateway: la única puerta; autentica y reparte |
| 8001 | Memory: la memoria, la búsqueda y las contradicciones |
| 8002 | Agents: el asistente, las rutinas y las aprobaciones |
| 8003 | Comms: la captura desde los canales |

> **Nota.** Si creaste la base local (`python scripts/local_db.py setup`), la memoria se guarda y sigue ahí al reiniciar; carga la demostración una sola vez. Si no, todo vive en memoria: al cerrar la terminal 1 se pierde y hay que volver a correr la terminal 3. No cargues también `dev_stack.py seed`: son notas que no van con el personaje.

<!-- SOLO_COMPLETO_INICIO -->

#### D.5 Apagar

1. En la terminal 2 pulsa Ctrl+C para detener la consola.
2. En la terminal 1 pulsa Ctrl+C para detener los servicios.

#### D.6 Configurar Telegram

1. En Telegram abre @BotFather, envía `/newbot` y sigue las preguntas. Te da un token.
2. Ponlo en el `.env` como `TELEGRAM_BOT_TOKEN=` y reinicia la terminal 1. Debe decir «Canal de Telegram: en marcha».
3. Escríbele al bot. Como aún no estás autorizado, te responde con tu número de usuario.
4. Ponlo en el `.env` como `TELEGRAM_ALLOWED_USER_IDS=` (varios, separados por comas) y reinicia la terminal 1.
5. Vuelve a escribirle: ahora contesta como el asistente.

> **Nota.** El canal le pregunta a Telegram por mensajes nuevos (long polling), así que funciona detrás de cualquier red y no expone la laptop a internet.

#### D.7 Conectar otro asistente por MCP

MindOS puede servir de memoria a otro asistente (Claude Desktop, Claude Code o cualquier cliente MCP). En la configuración MCP del cliente agrega:

```json
{
  "mcpServers": {
    "mindos": {
      "command": "python",
      "args": ["-m", "mindos_mcp.main", "--transport", "stdio"],
      "cwd": "C:/ruta/a/MindOS/mcp_server",
      "env": { "GATEWAY_URL": "http://localhost:8000", "MINDOS_API_KEY": "la llave del Gateway" }
    }
  }
}
```

<!-- word-table: caption=Herramientas que MindOS ofrece por MCP; widths=4.2,11.8 -->
| Herramienta | Qué hace |
|---|---|
| mindos_search | Busca en la memoria y devuelve citas. |
| mindos_ingest | Captura algo nuevo (título, contenido, tipo y origen). |
| mindos_context | Arma el contexto de un tema: lo parecido más sus conexiones, con citas. |
| mindos_ask_cognitive | Hace las preguntas de la parte B.6. |
| mindos_explain | Explica cómo se llegó a una conclusión. |

#### D.8 Correr las pruebas

1. Pruebas de Python: `python -m pytest -m "not integration" -q` en la raíz.
2. Pruebas del puente de WhatsApp: `npm test` dentro de `whatsapp/`.
3. Los resultados actualizados al 11/12/2026 están en [5.2 Pruebas](../5.02-pruebas/README.md).

#### D.9 Si algo falla

<!-- word-table: caption=Solución de problemas; widths=4.8,4.6,6.6 -->
| Qué pasa | Causa probable | Qué hacer |
|---|---|---|
| Inicio dice que la memoria está vacía | Se reiniciaron los servicios | Corre otra vez `python scripts/demo_escom.py`. |
| «No se pudo conectar con MindOS» al entrar | La terminal 1 no corre o falló | Revisa su salida y vuelve a levantarla. |
| El asistente contesta en «modo demostración» | No hay `ANTHROPIC_API_KEY` en el `.env` | Agrega la clave y reinicia la terminal 1. |
| El servicio de agentes no arranca | Copiaste `.env.example` como `.env` | Deja en el `.env` solo las variables de la tabla de D.3. |
| La búsqueda no encuentra algo | La búsqueda local es por palabras | Usa palabras de la nota (`baches`, `beca`, `parcial`). |
| Un puerto está ocupado | Otra copia sigue corriendo | Ciérrala o reinicia la laptop. |
| Cada captura tarda unos segundos | El arranque local no tiene Redis | Es normal en local; con Docker Compose no pasa. |
| La guía dice «No encontré…» | La demo no está cargada | Corre `demo_escom.py` y vuelve a pulsar **Siguiente**. |

#### D.10 Problemas conocidos

Los encontramos al preparar este documento y siguen abiertos:

- **Texto técnico al inicio de una respuesta: **a veces la respuesta del asistente empieza con «Returns JSON string.», que es texto interno de una herramienta.
- **Formato sin aplicar en las rutinas: **el resultado de una ejecución muestra los asteriscos del formato (`**`) en lugar de negritas.
- **Telegram solo texto: **las fotos y las notas de voz reciben un aviso en lugar de guardarse.
- **Sin servidor público: **la versión de Vercel es una vista previa y no deja entrar.

<!-- SOLO_COMPLETO_FIN -->

