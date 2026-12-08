# Guía de demostración de MindOS

Un recorrido de 12 a 15 minutos con MindOS usado como lo usaría un estudiante de Ingeniería en
Inteligencia Artificial en la ESCOM del IPN, a fin de semestre: Trabajo Terminal, parciales,
proyecto de PLN, beca y servicio social.

La idea que hay que transmitir es esta: **MindOS no guarda notas, guarda cómo piensas.** Recuerda de
dónde vino cada dato, por qué decidiste algo, cómo cambió una idea y dónde te contradices.

---

## 1. Antes de la demo (5 minutos)

1. Carga las credenciales del servidor de pruebas (`.env.pruebas`: usuario `damian`; la contraseña
   está en el comentario del archivo) y levanta el stack local:

   ```powershell
   Get-Content .env.pruebas | Where-Object { $_ -match '^[A-Z_]+=' } | ForEach-Object { $k, $v = $_ -split '=', 2; Set-Item "env:$k" $v }
   python scripts/dev_stack.py
   ```

   Sin el primer comando entras con las credenciales de desarrollo (`admin` / `mindos-dev`).

2. En otra terminal, levanta el Dashboard:

   ```powershell
   npm --prefix dashboard run dev
   ```

3. Carga la memoria del estudiante (tarda 4 o 5 minutos, porque sin Redis cada escritura espera
   unos segundos al bus de eventos):

   ```powershell
   python scripts/demo_escom.py
   ```

4. Abre <http://localhost:3000>, inicia sesión y entra a
   <http://localhost:3000/inicio?guia=1> para abrir la guía interactiva.

### La guía interactiva

Con `?guia=1` aparece un panel en la consola que lleva el recorrido de la sección 3 paso por paso:

- **Siguiente / Anterior** (o las flechas ← →, o Avance/Retroceso de página de un control de
  presentación) abre cada vista ya preparada: la búsqueda hecha, la nota abierta, el grafo
  dibujado, la pregunta escrita en el asistente.
- Un aro morado resalta en pantalla lo que hay que mostrar.
- Cada paso dice **qué hacer** y, en ámbar, **qué decir**. Algunos traen variantes (otras
  búsquedas u otras preguntas) para seguir sin salir del paso.
- **Ocultar** lo deja como una píldora en la esquina; **Cerrar** lo quita. Recuerda el paso aunque
  recargues la página. `?guia=0` lo cierra desde la URL.
- Busca los nodos de la demo por título en vivo, así que funciona después de cada recarga de
  `demo_escom.py`. Si no los encuentra, avisa que falta cargar la demo.

El panel no envía nada por ti: la pregunta del asistente y la nota de Capturar quedan escritas y
las envías tú, para que el público vea el clic.

> Sin la base local (ver abajo), todo corre en memoria: si reinicias los servicios, vuelve a correr
> el paso 3. Con la base local la demo se queda guardada; no la cargues dos veces, porque
> `demo_escom.py` duplicaría las notas.
> No cargues también `dev_stack.py seed`: son notas sobre MindOS que no van con el personaje.

### Memoria que se guarda (base local)

Si existe la base local, `dev_stack.py` la arranca y guarda ahí todo lo que importa: notas,
versiones, relaciones, conversaciones del asistente, rutinas, uso y los archivos capturados. Al
reiniciar el stack, o la laptop, todo sigue ahí. Es lo que conviene para el bot de Telegram que usa
el equipo. Si la base no existe, el stack trabaja en memoria como siempre.

Es un PostgreSQL aparte, con pgvector, en `~/MindOSData` y el puerto 5433: no toca otro
PostgreSQL que tengas instalado ni necesita Docker ni permisos de administrador. Se crea una sola
vez, con PostgreSQL 18 instalado y las Build Tools de Visual Studio (C++):

1. Compila pgvector (en «x64 Native Tools Command Prompt for VS 2022»):

   ```bat
   git clone --branch v0.8.7 https://github.com/pgvector/pgvector.git %USERPROFILE%\MindOSData\pgvector-src
   cd %USERPROFILE%\MindOSData\pgvector-src
   set "PGROOT=C:\Program Files\PostgreSQL\18"
   nmake /F Makefile.win
   ```

   No hace falta `nmake install`: el script copia la extensión a la carpeta de la base.

2. Crea la base y aplica las migraciones de Memory y Agents:

   ```powershell
   python scripts/local_db.py setup --pgvector $env:USERPROFILE\MindOSData\pgvector-src
   ```

Después, `python scripts/dev_stack.py` la usa solo y lo dice al arrancar («Memoria: se guarda
en…»). PostgreSQL se queda corriendo al detener el stack; `python scripts/local_db.py stop` lo
apaga y `status` dice cómo está. Para una demo desde cero sin tocar lo guardado:
`$env:DEV_STACK_STORE = "in_memory"` antes de `dev_stack.py`.

Todos los que usan el bot comparten esta memoria: lo que uno guarda, los demás lo ven.

### Telegram

Con `TELEGRAM_BOT_TOKEN` en el `.env`, `dev_stack.py` levanta también el canal de Telegram, y desde
el celular le puedes hablar a la misma memoria que ve el Dashboard. No abre ningún puerto: el canal
le pregunta a Telegram por mensajes nuevos (long polling), así que funciona en la laptop, detrás de
cualquier red.

Preparación, una sola vez:

1. En Telegram, abre @BotFather, envía `/newbot` y copia el token en el `.env` como
   `TELEGRAM_BOT_TOKEN`.
2. Levanta el stack y escríbele al bot. Como todavía no estás autorizado, te contesta con tu ID.
3. Ponlo en el `.env` como `TELEGRAM_ALLOWED_USER_IDS` (varios, separados por comas) y reinicia
   `dev_stack.py`. Cualquier otra cuenta solo recibe su ID; nunca llega al asistente.

En el bot, cada mensaje es una pregunta al asistente, con las mismas herramientas y fuentes que en
el Dashboard. `/nueva` empieza otra conversación y `/ayuda` muestra los comandos. Entiende texto y
notas de voz; las fotos y los documentos reciben un aviso.

**Notas de voz.** El bot descarga la nota, la transcribe en esta misma máquina con faster-whisper
(el audio no sale a ningún servicio externo), contesta primero «🎤 Escuché: …» para que se note si
entendió mal y después responde como si fuera texto. Acepta notas de voz y audios de hasta 10
minutos. Para activarlas, una sola vez:

```powershell
pip install faster-whisper
```

`dev_stack.py` lo detecta solo; sin él usa un transcriptor simulado y el bot contesta con un texto
de prueba en lugar de lo que dijiste. Usa el modelo `base` en
español, que cabe en poca RAM. La primera nota de voz descarga el modelo (unos 150 MB) y tarda
más; ensáyala antes de la demo. Con más memoria, `$env:STT_MODEL_SIZE = "small"` entiende mejor, y
`$env:STT_LANGUAGE = ""` deja que detecte el idioma.

**Las conversaciones en la consola.** La vista **Telegram** muestra las conversaciones del bot con
quién escribió cada una, sus respuestas y sus fuentes, y se actualiza sola cada 5 segundos. Sirve
para proyectar la consola mientras alguien le escribe al bot desde el celular. Cada conversación
guarda por qué canal llegó (consola, Telegram o rutina), así que la vista también puede mostrarlas
todas.

**La consola publicada.** La consola publicada en Vercel apunta al Gateway en `localhost:8000`. En
la misma PC que corre MindOS entra con normalidad; en otro equipo se queda en vista previa, porque
ahí no hay Gateway que conteste.

---

## 2. El personaje

Damián cursa el 7.º semestre de Ingeniería en IA en la ESCOM. Esta semana tiene:

- **Trabajo Terminal (TT1):** detección de baches con visión por computadora, con Andrea y Luis,
  dirigido por la Dra. Elena Ríos. Presentación ante sinodales en diciembre.
- **Segundo parcial de Redes Neuronales** el 4 de diciembre.
- **Proyecto final de PLN:** clasificador de quejas del Metro, exposición el 10 de diciembre.
- Renovar la beca, tramitar el servicio social en el CIC y decidir si hace la maestría.

Lo captura todo como le llega: notas de voz en el Metro, capturas del SAES, mensajes del grupo de
WhatsApp, PDFs de la CATT y resultados de sus experimentos.

*(Personas, profesores y cifras son ficticios.)*

---

## 3. El recorrido

### Paso 1 · Inicio: «esto es mi semestre» (1 min)

**Ruta:** Inicio

- Muestra las estadísticas: cuántos objetos hay, de qué tipos (proyectos, decisiones, hipótesis,
  tareas…) y lo más importante ahora.
- **Qué decir:** «No son archivos sueltos. Cada cosa tiene un tipo, una importancia y una
  confianza. Una hipótesis no vale lo mismo que un aviso oficial».

### Paso 2 · Buscar: encontrar y ver de dónde vino (2 min)

**Ruta:** Memoria → Buscar

Busca estas frases:

| Busca | Qué aparece |
|---|---|
| `examen redes neuronales` | La idea del tutor de estudio y lo que entra en el parcial (vino de una **nota de voz**) |
| `baches noche charcos` | La observación del grupo de WhatsApp y la hipótesis de la lluvia sintética |
| `beca` | La tarea de renovación con el promedio y el mínimo |

Abre un resultado para ver el panel de detalle.

- **Qué enseñar:** el **origen** de cada nota (nota de voz, captura del SAES, WhatsApp, PDF de la
  CATT, experimento) y sus **conexiones** con otras notas.
- **Qué decir:** «Si mañana dudo de un dato, sé exactamente de dónde salió».
- Copia el **identificador** de la nota «Trabajo Terminal: detección de baches…». Lo necesitas en
  los pasos 3 y 4.

### Paso 3 · Grafo: el TT como red (1 min)

**Ruta:** Memoria → Grafo, y pega el identificador del TT.

- Se ven el equipo (Andrea, Luis), la directora, la pregunta de qué detector usar, las pruebas,
  las decisiones y la idea del mapa de baches que salió de un hackathon.
- **Qué decir:** «Las relaciones están tipadas: esto *responde* a aquello, esto *respalda* lo
  otro, esto *decide* sobre el proyecto».

### Paso 4 · Línea de tiempo: cómo cambió una idea (2 min)

**Ruta:** Buscar `objetivo trabajo terminal`, copia el identificador de «Objetivo general del
Trabajo Terminal» y pégalo en Memoria → Línea de tiempo.

- Tiene **tres versiones**: una app genérica (agosto), video propio de la CDMX (septiembre) y tiempo
  real preentrenando con RDD2022 (noviembre, después de la asesoría).
- Mueve el control de fecha («as-of») para mostrar qué pensaba en cada momento.
- Las tres versiones quedan guardadas con segundos de diferencia, porque la API no permite fechar
  hacia atrás. El mes de cada una va en el texto; dilo así si alguien se fija en la hora.
- **Qué decir:** «MindOS no sobrescribe. Puedo preguntar qué pensaba antes de la asesoría».

### Paso 5 · Contradicciones: el momento «ajá» (2 min)

**Ruta:** Pensamiento → Contradicciones

Busca `TT1 diciembre` y después `protocolo dataset`.

1. **La fecha de TT1:** el grupo de WhatsApp dice 12 de diciembre; el correo oficial de la CATT
   dice del 8 al 10. MindOS lo marca y explica que gana la fuente oficial.
2. **El protocolo contra la decisión:** el protocolo registrado promete un dataset 100 % propio,
   pero en noviembre se decidió preentrenar con RDD2022. Hay que actualizar el protocolo antes de
   la evaluación.
- **Qué decir:** «Esto es lo que un cuaderno nunca te avisa».

### Paso 6 · Razonamiento: por qué decidí YOLOv8 (2 min)

**Ruta:** Pensamiento → Siete preguntas, pestaña de decisiones, tema `detector baches`: aparece
la decisión con su motivo. Para ver el razonamiento completo, busca `detector baches` en Buscar,
abre «Decisión: YOLOv8s como detector del TT» y usa el botón que lleva a **Razonamiento** (también
se llega desde «pensamiento reciente» en Inicio).

- La decisión trae su **motivo** (23 FPS contra 4 FPS; solo 3 puntos de mAP de diferencia) y la
  **evidencia**: las dos pruebas y la ficha de YOLOv8.
- El episodio de razonamiento del agente muestra los pasos: planear, buscar las pruebas en la
  memoria, revisar que la comparación sea justa y concluir.
- **Qué decir:** «Dentro de seis meses, cuando un sinodal me pregunte por qué YOLO, la respuesta
  y sus pruebas están aquí».

Otras decisiones para enseñar: `BETO mBERT` (PLN) y `GPU laboratorio Colab`.

La consulta por tema también encuentra decisiones que no nombran el tema: «YOLOv8s como detector»
no dice «TT», pero está enlazada al proyecto con una relación *decide*. Por eso, en el Asistente o
en el bot, «¿Qué decidí sobre el TT?» devuelve las decisiones del Trabajo Terminal y no solo las
notas que lo mencionan.

### Paso 7 · Asistente: preguntarle a mi propia memoria (3 min)

**Ruta:** Asistente

El asistente usa Claude y busca en la memoria con sus herramientas. Preguntas que funcionan bien:

- «¿Qué tengo que entregar antes del 10 de diciembre?»
- «Hazme tres preguntas tipo examen con lo que entra en el parcial de Redes Neuronales.»
- «¿Por qué elegimos YOLOv8s y qué riesgo queda pendiente?»
- «¿Me conviene más la maestría en el CIC o trabajar? Usa lo que tengo anotado.»

Abre las **fuentes** que cita en el margen: cada afirmación apunta a una nota real.

### Paso 8 · Capturar en vivo (1 min)

**Ruta:** Memoria → Capturar

Escribe algo del momento, por ejemplo:

> La Dra. Ríos pidió agregar una sección de trabajos relacionados con al menos 10 artículos
> de 2023 en adelante.

Después búscalo en Buscar (`trabajos relacionados artículos`). Tarda unos segundos en guardarse.

**Con Telegram:** hazlo desde el celular, frente al público. Escríbele al bot «Guarda que la Dra.
Ríos pidió…»: el asistente lo guarda en la memoria y en la consola aparece con la misma búsqueda.
Remata con una pregunta, por ejemplo «¿Qué me falta para el TT1?», y enseña las fuentes al final
de la respuesta. Si tienes faster-whisper, haz la captura con una **nota de voz**: es como lo haría
Damián en el Metro. Con la vista **Telegram** abierta en la consola, el público ve llegar la
conversación sin que cambies de pantalla.

### Paso 9 · Rutinas: que trabaje por mí (1 min)

**Ruta:** Agentes → Rutinas

- **Resumen del domingo:** cada domingo a las 20:00 arma la lista de entregas y exámenes de la
  semana.
- **Repaso antes del parcial:** el 3 de diciembre a las 21:00 genera preguntas tipo examen.
- **Ojo:** «Ejecutar ahora» usa la API de Claude y gasta saldo (unos centavos por corrida).

### Cierre (30 s)

«Lo que viste es mi semestre: qué sé, de dónde lo saqué, qué decidí y por qué, y dónde me
contradigo. Lo siguiente es llevarlo a un servidor de casa con Postgres para que viva 24/7». Si
hay tiempo, abre <http://localhost:3000/produccion> para mostrar el camino a producción.

---

## 4. Si algo falla

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Inicio dice que la memoria está vacía | Se reiniciaron los servicios y no hay base local | `python scripts/demo_escom.py`, o crea la base local para no perderla |
| `dev_stack.py` dice «No se pudo preparar la base local» | PostgreSQL local no arrancó o falló una migración | Revisa `~/MindOSData/postgres.log`; para seguir sin guardar, `$env:DEV_STACK_STORE = "in_memory"` |
| La búsqueda no encuentra algo | La búsqueda local es por palabras, no por sinónimos | Usa palabras que aparezcan en la nota (`baches`, `beca`, `parcial`) |
| El asistente responde en «modo demostración» | No hay `ANTHROPIC_API_KEY` en el `.env` | Agrega la clave y reinicia `dev_stack.py` |
| La guía dice «No encontré…» | La demo no está cargada o se reinició la memoria | `python scripts/demo_escom.py` y vuelve a pulsar Siguiente |
| `/produccion` da error 500 por `mermaid` | Faltan dependencias del Dashboard | `npm --prefix dashboard install` y reinicia el Dashboard |
| El bot dice «Escuché: [Simulación STT…]» | faster-whisper no está instalado y el stack usa el transcriptor simulado | `pip install faster-whisper` y reinicia `dev_stack.py` |
| El bot contesta «No pude escuchar ese audio» | Falló la descarga del modelo o el audio no se pudo leer | Revisa la conexión y la salida de Memory; la primera nota de voz tarda más porque descarga el modelo |
| La consola manda a «Entrar» a media demo | La sesión venció (o el Gateway la rechazó) | Vuelve a iniciar sesión; la consola cierra la sesión vencida en vez de mostrar errores en cada vista |
| La consola publicada se queda en «vista previa» | Se abrió en un equipo donde MindOS no está corriendo | Ábrela en la PC que corre el stack, o usa <http://localhost:3000> |
| Cada captura tarda unos segundos | El stack local no tiene Redis y el aviso de eventos agota su tiempo | Es normal en local; con `docker compose` no pasa |

La búsqueda local usa embeddings léxicos (`EMBEDDING_PROVIDER=lexical`), que encuentran por
palabras compartidas. Con Ollama en marcha y `EMBEDDING_PROVIDER=ollama` la búsqueda pasa a ser
semántica (`nomic-embed-text`).
