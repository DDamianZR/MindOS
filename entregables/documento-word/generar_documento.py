"""Arma el documento Word de entregables de MindOS con las capturas de `capturas/`.

    python entregables/documento-word/generar_documento.py

Las capturas se sacan del Dashboard corriendo en local con la demo cargada
(`scripts/dev_stack.py` + `scripts/demo_escom.py`).
"""
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

HERE = Path(__file__).resolve().parent
CAP = HERE / "capturas"
OUT = HERE / "Entregables_MindOS_AyDS.docx"

MAX_W_CM = 16.0
MAX_H_CM = 19.5

doc = Document()

# ---------- estilos base ----------
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.15
for name, size in (("Heading 1", 16), ("Heading 2", 13), ("Heading 3", 11.5)):
    h = doc.styles[name]
    h.font.name = "Calibri"
    h.font.size = Pt(size)
    h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")

sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(27.94), Cm(21.59)  # carta
sec.left_margin = sec.right_margin = Cm(2.5)
sec.top_margin = sec.bottom_margin = Cm(2.2)

fig_n = 0
tab_n = 0


def field(paragraph, instr):
    run = paragraph.add_run()
    a = OxmlElement("w:fldChar")
    a.set(qn("w:fldCharType"), "begin")
    b = OxmlElement("w:instrText")
    b.set(qn("xml:space"), "preserve")
    b.text = instr
    c = OxmlElement("w:fldChar")
    c.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t")
    t.text = "1" if "PAGE" in instr else "Clic derecho > Actualizar campo para ver el índice."
    d = OxmlElement("w:fldChar")
    d.set(qn("w:fldCharType"), "end")
    for el in (a, b, c, t, d):
        run._r.append(el)


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear")
    s.set(qn("w:color"), "auto")
    s.set(qn("w:fill"), color)
    tcPr.append(s)


def h1(text):
    doc.add_heading(text, level=1)


def h2(text):
    doc.add_heading(text, level=2)


def h3(text):
    doc.add_heading(text, level=3)


def p(text, bold_lead=None, italic=False):
    par = doc.add_paragraph()
    if bold_lead:
        par.add_run(bold_lead).bold = True
    r = par.add_run(text)
    r.italic = italic
    return par


def bullets(items):
    for it in items:
        par = doc.add_paragraph(style="List Bullet")
        if isinstance(it, tuple):
            par.add_run(it[0]).bold = True
            par.add_run(it[1])
        else:
            par.add_run(it)


def numbered(items):
    for it in items:
        doc.add_paragraph(it, style="List Number")


def table(header, rows, widths=None, caption=None):
    global tab_n
    if caption:
        tab_n += 1
        c = doc.add_paragraph()
        r = c.add_run(f"Tabla {tab_n}. {caption}")
        r.bold = True
        r.font.size = Pt(9.5)
        c.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, txt in enumerate(header):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(txt)
        run.bold = True
        run.font.size = Pt(9.5)
        shade(cell, "DCE6F1")
    for row in rows:
        cells = t.add_row().cells
        for i, txt in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(txt))
            run.font.size = Pt(9.5)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()
    return t


def img(name, caption, max_h=MAX_H_CM):
    global fig_n
    path = CAP / f"{name}.png"
    w, h = Image.open(path).size
    width = MAX_W_CM
    if width * h / w > max_h:
        width = max_h * w / h
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.keep_with_next = True
    par.add_run().add_picture(str(path), width=Cm(width))
    fig_n += 1
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(f"Figura {fig_n}. {caption}")
    r.italic = True
    r.font.size = Pt(9.5)


def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


# ---------- pie de página con número ----------
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
fp.add_run("MindOS · Análisis y Diseño de Sistemas · pág. ").font.size = Pt(9)
field(fp, "PAGE")

# ======================================================================
# PORTADA
# ======================================================================
for _ in range(3):
    doc.add_paragraph()
for txt, size, bold in (
    ("Instituto Politécnico Nacional", 16, True),
    ("Análisis y Diseño de Sistemas", 13, False),
    ("", 11, False),
    ("Proyecto de Desarrollo de Software", 13, False),
    ("MindOS", 30, True),
    ("Una memoria personal que guarda lo que piensas, de dónde salió y por qué lo decidiste", 12, False),
    ("", 11, False),
    ("Documento de artefactos y entregables", 13, True),
):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run(txt)
    r.font.size = Pt(size)
    r.bold = bold
for _ in range(3):
    doc.add_paragraph()
par = doc.add_paragraph()
par.alignment = WD_ALIGN_PARAGRAPH.CENTER
par.add_run("Equipo\n").bold = True
par.add_run(
    "Aldo [apellidos] · Requerimientos\n"
    "Jenifer [apellidos] · UX/UI\n"
    "Diego [apellidos] · Programación\n"
    "Israel [apellidos] · Servidores e infraestructura"
)
doc.add_paragraph()
par = doc.add_paragraph()
par.alignment = WD_ALIGN_PARAGRAPH.CENTER
par.add_run("Profesora: [nombre]\nGrupo: [grupo]\nDiciembre de 2026")
page_break()

# ======================================================================
# CARÁTULA DE VERSIONES + ÍNDICE
# ======================================================================
h1("Carátula de versiones")
p("Llevamos esta tabla en todos los artefactos. Aquí va la del documento que los junta.")
table(
    ["Versión", "Fecha", "Autor", "Cambio"],
    [
        ["0.1", "03/12/2026", "Diego", "Primera versión: estructura, capturas del sistema corriendo y resumen de cada artefacto."],
        ["0.2", "[fecha]", "[quién]", "[revisión de Aldo, Jenifer e Israel sobre su parte]"],
        ["1.0", "[fecha]", "Equipo", "[versión que se entrega]"],
    ],
    widths=[1.6, 2.3, 2.3, 9.8],
)

h1("Índice")
field(doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u')
page_break()

# ======================================================================
# 1. INTRODUCCIÓN
# ======================================================================
h1("1. Qué es MindOS")
p(
    "MindOS es el proyecto que desarrollamos durante el semestre. Parte de un problema muy común entre "
    "estudiantes: apuntamos cosas en muchos lados (notas de voz, WhatsApp, capturas del SAES, "
    "PDFs) y cuando las necesitamos ya no sabemos dónde quedaron, ni de dónde salió el dato, ni por qué "
    "habíamos decidido algo."
)
p(
    "MindOS guarda todo eso en un solo lugar, pero no como notas sueltas. Cada cosa que se captura se "
    "vuelve un objeto con tipo (nota, decisión, hipótesis, tarea…), con su origen y con versiones. Si una "
    "idea cambia, la versión anterior no se borra. Sobre esa memoria hay un asistente (usa Claude) que "
    "responde preguntas citando las notas de donde saca la respuesta, y un detector que avisa cuando dos "
    "cosas que guardaste se contradicen."
)
p(
    "Para la demostración cargamos la memoria de un estudiante ficticio de la ESCOM que está a fin de "
    "semestre (Trabajo Terminal, parciales, beca y servicio social). Todas las capturas de este documento "
    "son del sistema corriendo de verdad en nuestra computadora, con esa memoria cargada. Las personas, "
    "profesores y cifras de la demo son inventados."
)
p("Repositorio: https://github.com/DDamianZR/MindOS", bold_lead="")

p("El documento sigue el orden del PDF de artefactos del curso:")
bullets([
    "Sección 2: Requerimientos.",
    "Sección 3: Modelo de análisis.",
    "Sección 4: Modelo de diseño.",
    "Sección 5: Implementación y pruebas.",
    "Sección 6: El producto funcionando (las capturas que también van en las diapositivas del video).",
    "Sección 7: Uso de IA en el proyecto.",
])
p(
    "Cada artefacto completo está en el repositorio. Aquí ponemos lo principal de cada uno y el diagrama "
    "o la pantalla que lo muestra, para que se pueda revisar sin abrir todos los archivos."
)
page_break()

# ======================================================================
# 2. REQUERIMIENTOS
# ======================================================================
h1("2. Requerimientos")

h2("2.1 Visión del producto")
p(
    "Usamos la plantilla de visión de Karl Wiegers. Antes de escribirla hicimos la actividad de "
    "«Design the Product Box», que nos ayudó a ponernos de acuerdo en qué era lo más importante."
)
p(
    "Para una persona que captura lo que piensa, decide y aprende desde los canales que ya usa, y que "
    "necesita recuperarlo meses después sin perder la versión anterior, MindOS es un sistema de memoria "
    "personal que guarda cada captura como un objeto versionado y con su origen, detecta contradicciones "
    "y ofrece un asistente que consulta esa memoria. A diferencia de un chat con IA, que guarda pedazos "
    "de conversación sin estructura ni origen, en MindOS la memoria es el producto y el asistente es "
    "solo la forma de hablar con ella.",
    italic=True,
)
table(
    ["Elemento de la caja", "Lo que pusimos"],
    [
        ["Nombre", "MindOS"],
        ["Eslogan", "Todo lo que sabes, con su porqué."],
        ["Beneficios", "Nada se borra: todo queda en versiones. Cada dato sabe de dónde vino. Te avisa si te contradices. "
                       "El asistente responde con fuentes y no hace nada delicado sin tu aprobación."],
        ["Características", "Captura por consola web, WhatsApp, Telegram, línea de comandos y clientes MCP. "
                            "Búsqueda, grafo, línea de tiempo, contradicciones, explicación del razonamiento, "
                            "asistente y rutinas programadas."],
        ["Lo que no hace (por ahora)", "No es multiusuario, no tiene app nativa (es PWA), no lee correo ni calendario "
                                       "y todavía no está publicado en un servidor 24/7."],
    ],
    widths=[4.5, 11.5],
    caption="Product Box de MindOS",
)

h2("2.2 Stakeholders y actores")
p(
    "Separamos stakeholders (a quién le importa el proyecto) de actores (quién o qué interactúa con el "
    "sistema), porque no son lo mismo: Ollama, por ejemplo, es actor pero no stakeholder."
)
table(
    ["Stakeholder", "Interés", "Qué espera"],
    [
        ["Usuario dueño de la memoria", "Alto", "Que no se pierda nada y poder confiar en lo que le responde el asistente."],
        ["Equipo de desarrollo", "Alto", "Entregar el proyecto funcionando y poder explicarlo en la defensa."],
        ["Profesora de la materia", "Alto", "Que los artefactos correspondan al sistema real."],
        ["Anthropic (API de Claude)", "Bajo", "Proveedor del modelo; se paga por uso."],
        ["Telegram y WhatsApp", "Bajo", "Canales externos; solo se usan sus API."],
    ],
    widths=[5, 2, 9],
    caption="Registro resumido de stakeholders",
)
table(
    ["Actor", "Tipo", "Para qué usa el sistema"],
    [
        ["Usuario (dueño)", "Humano, primario", "Captura, busca, pregunta, revisa contradicciones, aprueba acciones y programa rutinas."],
        ["Asistente externo por MCP", "Sistema, primario", "Claude Desktop u otro cliente usa MindOS como memoria de largo plazo."],
        ["Planificador de rutinas", "Sistema, primario", "Cada 30 segundos revisa qué rutinas activas ya tocan y las ejecuta."],
        ["WhatsApp / Telegram", "Sistema, secundario", "Llevan los mensajes del usuario al sistema y regresan la respuesta."],
        ["API de Claude", "Sistema, secundario", "Genera las respuestas del asistente."],
        ["Ollama", "Sistema, secundario", "Calcula los embeddings para buscar por significado y confirma contradicciones."],
    ],
    widths=[4.2, 3.3, 8.5],
    caption="Actores",
)

h2("2.3 Especificación de requerimientos (SRS)")
p(
    "Usamos el formato IEEE 830 pero solo con las secciones que pudimos llenar. En total tenemos 30 "
    "requerimientos funcionales y 22 no funcionales. Los no funcionales los clasificamos con la taxonomía "
    "de Sommerville y cada uno tiene la forma de medirlo. Aquí van los más importantes:"
)
table(
    ["Id", "Requerimiento funcional", "Prioridad"],
    [
        ["RF-01", "El usuario entra con usuario y contraseña; el sistema le da un token (JWT) que dura 24 horas.", "Alta"],
        ["RF-04", "Cada captura crea un objeto nuevo o una versión nueva de uno que ya existe.", "Alta"],
        ["RF-05", "Si la captura trae origen (WhatsApp, PDF, nota de voz…), se guarda junto con la versión.", "Alta"],
        ["RF-07", "Archivar oculta un objeto, pero no lo borra. Se puede restaurar.", "Alta"],
        ["RF-09", "Si se guarda un hecho o una hipótesis, se compara con los 5 más parecidos y se marca la contradicción solo si el modelo la confirma.", "Alta"],
        ["RF-10", "La búsqueda encuentra por significado y no muestra lo archivado.", "Alta"],
        ["RF-15", "Se puede ver cómo estaba la memoria en una fecha pasada.", "Alta"],
        ["RF-16", "Una acción delicada del agente no se ejecuta: queda esperando aprobación.", "Alta"],
        ["RF-18", "El asistente responde en streaming y puede usar herramientas de memoria (hasta 10 rondas).", "Alta"],
        ["RF-22", "Una rutina creada por el asistente nace pendiente de activar; solo el usuario la activa.", "Media"],
    ],
    widths=[1.6, 12.2, 2.2],
    caption="Requerimientos funcionales principales",
)
table(
    ["Id", "Tipo", "Requerimiento", "Cómo se comprueba"],
    [
        ["RNF-01", "Rendimiento", "Máximo 120 peticiones por minuto por IP.", "La petición 121 en el mismo minuto recibe 429."],
        ["RNF-03", "Espacio", "Ninguna petición pasa de 10 MiB.", "Mandar 11 MiB y esperar 413."],
        ["RNF-07", "Confiabilidad", "Si el modelo falla, no se inventa una contradicción.", "Prueba automática con el modelo simulando error."],
        ["RNF-08", "Confiabilidad", "Si una rutina falla, se anota el error y se agenda la siguiente.", "Prueba automática de rutinas."],
        ["RNF-10", "Seguridad", "La contraseña solo se guarda como hash Argon2id.", "Revisar configuración; un hash vacío no deja entrar."],
    ],
    widths=[1.7, 2.4, 6.2, 5.7],
    caption="Requerimientos no funcionales (selección)",
)

h2("2.4 Reglas de negocio")
p("Las escribimos con el formato detallado de Scott Ambler. Son 18; estas son las que más definen el producto:")
table(
    ["Id", "Regla", "Ejemplo"],
    [
        ["RN-01", "Nada de lo capturado se borra. Archivar solo oculta.", "Archivo una nota; no sale en la búsqueda, pero sigue en el historial y la puedo restaurar."],
        ["RN-03", "Si una captura nueva se parece 92 % o más a una existente, se trata como casi duplicado.", "La misma nota reenviada por WhatsApp queda enlazada a la original."],
        ["RN-04", "Las decisiones nunca se fusionan por parecido.", "Registrar dos veces «usar Postgres» deja dos decisiones distintas."],
        ["RN-05", "Solo hechos e hipótesis pueden contradecirse.", "Una idea o una nota no generan contradicciones."],
        ["RN-07", "Lo delicado espera a una persona.", "El agente no puede activar solo una rutina que él mismo propuso."],
    ],
    widths=[1.6, 6.4, 8],
    caption="Reglas de negocio principales",
)

h2("2.5 Gestión del proyecto")
p(
    "Trabajamos con un backlog de historias de usuario agrupadas por fase (captura, memoria, "
    "pensamiento, agente, consola y producción). El tablero lo llevamos en el repositorio: cada tarea "
    "tiene su estado y su criterio de terminado, y cada cambio entró por pull request. En la consola "
    "dejamos además una página con el avance hacia producción."
)
page_break()

# ======================================================================
# 3. ANÁLISIS
# ======================================================================
h1("3. Modelo de análisis")
p(
    "Todos los diagramas los hicimos con PlantUML y Mermaid y los metimos dentro de la propia consola, en "
    "la sección Diagramas, para tenerlos siempre a la mano y que se actualicen junto con el código. Las "
    "imágenes de esta sección son capturas de esa sección."
)

h2("3.1 Modelo de contexto")
p(
    "Usamos el diagrama de contexto de C4 (Simon Brown). En el centro está MindOS, a la izquierda el "
    "usuario y alrededor los sistemas externos con los que habla: WhatsApp, la API de Claude, Ollama y "
    "los asistentes externos que se conectan por MCP."
)
img("d-contexto-c4", "Diagrama de contexto C4 de MindOS.")

h2("3.2 Características de alto nivel: casos de uso")
p(
    "Para las características de alto nivel escogimos el diagrama general de casos de uso. Lo dividimos "
    "en dos: captura y consulta. Este es el de captura."
)
img("d-casos-de-uso", "Diagrama de casos de uso de captura de conocimiento.")

h2("3.3 Modelo de dominio")
p(
    "El modelo de dominio tiene dos partes. El Knowledge Graph guarda lo que se sabe: objetos, versiones, "
    "relaciones y fuentes. El Thinking Graph guarda cómo se llegó a algo: episodios de razonamiento y sus "
    "pasos. La clase que más nos costó definir fue ObjectVersion, porque de ella depende que nada se borre."
)
img("d-clases", "Diagrama de clases del modelo de dominio.")

h2("3.4 Diccionario de datos")
p(
    "Hicimos la versión 1 siguiendo el ejemplo del capítulo 13 de Wiegers y Beatty. El diagrama muestra "
    "cada tabla con sus campos y tipos; en el repositorio está también en forma de tabla."
)
img("d-diccionario", "Diagrama del diccionario de datos.")

h2("3.5 Especificación de requerimientos: CU-01 Capturar conocimiento")
p(
    "Especificamos cinco casos de uso: capturar, buscar, preguntar al asistente, resolver una aprobación y "
    "programar una rutina. Cada uno lleva su texto de caso de uso, historias de usuario, pruebas de "
    "aceptación, diseño de la pantalla y datos. Como ejemplo ponemos el primero resumido."
)
table(
    ["Campo", "Valor"],
    [
        ["Actor primario", "Usuario (dueño de MindOS)"],
        ["Precondición", "Hay sesión iniciada."],
        ["Disparador", "El usuario escribe una nota (o adjunta foto, PDF o audio) y pulsa «Guardar»."],
        ["Flujo básico", "1. La consola manda el mensaje al Gateway.\n2. Comms lo publica en el bus de eventos y responde 201.\n"
                         "3. El pipeline de Memory lo lee; si trae archivo, saca el texto (OCR o transcripción).\n"
                         "4. Revisa si ya existe algo casi igual.\n5. Guarda el objeto, su versión, su origen y su embedding.\n"
                         "6. Si encuentra notas relacionadas, crea las relaciones."],
        ["Flujos alternos", "Sin internet: la nota se queda en cola y se manda sola al volver la conexión. "
                            "Casi duplicado: se crea y se enlaza con la original."],
        ["Excepciones", "401 sin sesión, 413 si pasa de 10 MiB, 429 si se excede el límite, 503 si el bus no responde."],
        ["Postcondición", "Existe una versión nueva con su origen. Nada se borró."],
    ],
    widths=[3.5, 12.5],
    caption="Texto de especificación de CU-01",
)
table(
    ["HU", "Historia", "Prueba de aceptación"],
    [
        ["HU-01.1", "Como usuario quiero escribir una nota y guardarla para no perder una idea.",
         "Dado un texto y sesión válida, al pulsar Guardar aparece «Capturado (id …). Se procesará en segundo plano.»"],
        ["HU-01.2", "Como usuario quiero adjuntar foto, PDF o audio.",
         "Se aceptan image/*, audio/* y .pdf; si no sale texto y no hay nota, no se crea nada."],
        ["HU-01.3", "Como usuario quiero que la nota espere si no hay red.",
         "Sin conexión, el aviso dice que se enviará sola; al reconectar se envía."],
    ],
    widths=[1.8, 6.6, 7.6],
    caption="Historias de usuario y pruebas de aceptación de CU-01",
)
p("Diseño de la pantalla de CU-01, ya funcionando después de pulsar «Guardar»:")
img("11-capturar", "Pantalla Capturar con el aviso de captura exitosa.")

h2("3.6 Modelo de comportamiento")
p(
    "Para el comportamiento hicimos diagramas de actividades de los escenarios de los casos de uso y una "
    "máquina de estados del ciclo de vida de un objeto. Un objeto empieza vigente y puede pasar a "
    "reemplazado por una versión nueva o a archivado, pero ningún estado lo elimina."
)
img("d-estados", "Máquina de estados del ciclo de vida de un objeto cognitivo.")

h2("3.7 Algoritmos")
p(
    "Elegimos diagrama de flujo para el turno del asistente, que es el algoritmo más difícil del sistema: "
    "el modelo puede pedir herramientas varias veces antes de responder, y hay que cortar si se pasa de "
    "10 rondas o si una herramienta falla."
)
img("d-algoritmo", "Diagrama de flujo del turno del asistente.", max_h=17)

h2("3.8 Flujo de navegación")
p(
    "La navegación la modelamos como máquina de estados: cada pantalla es un estado y los enlaces del "
    "menú son las transiciones. Sin sesión, cualquier ruta lleva al login. También hicimos un storyboard "
    "con el recorrido de capturar algo y luego recuperarlo."
)
img("d-navegacion", "Flujo de navegación de la consola.")
img("d-storyboard", "Storyboard: capturar y recuperar.")
page_break()

# ======================================================================
# 4. DISEÑO
# ======================================================================
h1("4. Modelo de diseño")

h2("4.1 Estilo arquitectónico")
p(
    "MindOS está hecho con microservicios: Gateway, Memory, Agents y Comms, cada uno en su proceso, más "
    "el puente de WhatsApp, el servidor MCP, PostgreSQL, Redis y Traefik. Dentro de cada servicio usamos "
    "arquitectura hexagonal (puertos y adaptadores): la lógica no sabe si guarda en Postgres o en memoria."
)
p(
    "Con los nombres del capítulo 6 de Bruegge y Dutoit, el estilo que más se parece es cliente-servidor: "
    "el Gateway es la única entrada y los demás servicios son servidores de su propia API. Por dentro, cada "
    "servicio es una arquitectura en capas cerrada, y la parte de captura funciona como tubería y filtro "
    "(entra el mensaje, se procesa por pasos y sale conocimiento)."
)
img("d-arquitectura", "Diagrama de microservicios (estilo arquitectónico).")

h2("4.2 Modelo de objetos")
p(
    "El diagrama de objetos muestra un caso concreto: una decisión con dos versiones, su fuente y la "
    "evidencia que la respalda. Nos sirvió para revisar que el modelo de clases sí aguantaba el caso real."
)
img("d-objetos", "Diagrama de objetos de una decisión con versiones.")

h2("4.3 Modelo de interacción y dinámico")
p(
    "Del análisis de robustez sacamos los diagramas de secuencia y de comunicación. El de secuencia "
    "muestra cómo el Gateway autentica, limita peticiones y reenvía al servicio interno."
)
img("d-secuencia", "Diagrama de secuencia de autenticación y proxy en el Gateway.", max_h=18)
p("El de comunicación muestra un turno del asistente, desde la consola hasta la API de Claude y Memory:")
img("d-comunicacion", "Diagrama de comunicación de un turno del asistente.")

h2("4.4 Componentes de software")
p(
    "Hicimos los componentes en UML y también en C4. Este es el de C4 para Memory, que es el servicio "
    "más grande: rutas, pipeline de captura, búsqueda y almacenes."
)
img("d-componentes-c4", "Diagrama de componentes C4 del servicio Memory.")
img("d-componentes", "Diagrama de componentes UML del sistema.")

h2("4.5 Modelo de despliegue")
p(
    "El despliegue está pensado para un servidor Ubuntu en casa con Docker Compose. Solo Traefik abre "
    "puertos hacia afuera (80 y 443) y todo lo demás vive en una red interna. Ollama corre en otra "
    "máquina de la red local. Para la demo de la materia levantamos todo en una laptop sin Docker."
)
img("d-despliegue", "Diagrama de despliegue.", max_h=18)
page_break()

# ======================================================================
# 5. IMPLEMENTACIÓN Y PRUEBAS
# ======================================================================
h1("5. Implementación y pruebas")

h2("5.1 Código")
p(
    "El backend está en Python 3 con FastAPI; la consola en Next.js con TypeScript; el puente de WhatsApp "
    "en Node.js. Las partes que elegimos explicar a nivel código (el zoom de C4 al nivel de clases) son:"
)
bullets([
    ("IngestionPipelineService", ": recibe el mensaje del bus, extrae el texto de archivos y llama a la ingesta."),
    ("ContradictionDetector", ": busca los 5 objetos más parecidos y le pregunta al modelo si de verdad se contradicen."),
    ("El turno del asistente", ": el ciclo de herramientas con el tope de 10 rondas (el del diagrama de flujo de la sección 3.7)."),
    ("El Gateway", ": autenticación, límite de peticiones y reenvío a cada servicio."),
])
p("El diagrama de clases de software lo sacamos por ingeniería inversa del código con pyreverse y tplant.")

h2("5.2 Pruebas")
p(
    "Tenemos pruebas automáticas con pytest para todos los servicios de Python y con node --test para "
    "WhatsApp. Corren solas en GitHub Actions con cada pull request. Esta es la corrida que hicimos para "
    "este documento:"
)
img("pruebas-pytest", "Resultado de la corrida de pruebas automáticas.", max_h=8)
p("Algunos datos de prueba de las funciones más delicadas:")
table(
    ["Función", "Dato de prueba", "Resultado esperado"],
    [
        ["Deduplicación", "Dos textos casi iguales (similitud 0.99)", "Se crea el segundo y queda enlazado con DUPLICATE_OF."],
        ["Contradicciones", "«La evaluación de TT1 es el 12 de diciembre» contra «Evaluaciones de TT1 del 8 al 10 de diciembre»",
         "Se marca la contradicción con confianza 0.9."],
        ["Contradicciones", "Dos hechos compatibles del mismo proyecto", "No se crea contradicción."],
        ["Rutinas", "Cron inválido «99 9 * * 1» o texto como «mañana a las 9»", "Se rechaza al crear la rutina."],
        ["Gateway", "121 peticiones en un minuto desde la misma IP", "La 121 recibe 429."],
        ["Gateway", "Llave de servicio intentando activar una rutina", "403: solo una persona con sesión puede."],
    ],
    widths=[3, 7, 6],
    caption="Datos de prueba",
)
p("Y pruebas de aceptación que corrimos a mano sobre el sistema, con la demo cargada:")
table(
    ["Prueba", "Pasos", "Resultado"],
    [
        ["Capturar", "Escribir una nota y pulsar Guardar", "Aparece «Capturado». Pasó (figura de la sección 3.5)."],
        ["Buscar con origen", "Buscar «baches noche charcos» y abrir el resultado", "Se ve que vino de WhatsApp. Pasó."],
        ["Contradicción", "Buscar el tema «TT1 diciembre»", "Aparecen las dos fechas y gana la fuente oficial. Pasó."],
        ["Versiones", "Abrir la línea de tiempo del objetivo del TT", "Se ven las tres versiones. Pasó."],
        ["Asistente con fuentes", "Preguntar qué hay que entregar antes del 10 de diciembre", "Responde y cita las notas. Pasó."],
    ],
    widths=[3, 6.5, 6.5],
    caption="Pruebas de aceptación",
)

h2("5.3 Repositorio de versiones")
p(
    "El código está en GitHub: https://github.com/DDamianZR/MindOS. Cada integrante trabaja en su rama "
    "y los cambios entran por pull request revisado por otra persona del equipo. Le damos acceso a la "
    "profesora solo para revisión."
)
page_break()

# ======================================================================
# 6. PRODUCTO FUNCIONANDO
# ======================================================================
h1("6. El producto funcionando")
p(
    "Estas son las diez capturas que también van en las diapositivas del video. Siguen el orden en que "
    "presentamos la demo: entrar, ver la memoria, buscar, ver conexiones, ver cómo cambió una idea, "
    "detectar contradicciones, explicar una decisión, preguntarle al asistente y programar rutinas."
)

shots = [
    ("01-login", "Inicio de sesión",
     "Es la única pantalla sin sesión. El sistema es de un solo usuario, así que solo hay una cuenta."),
    ("02-inicio", "Inicio",
     "La portada muestra cuántos objetos hay en la memoria (42 en la demo), cuántas contradicciones "
     "encontró (2), cuántos turnos lleva el asistente y lo nuevo de la semana."),
    ("05-buscar-detalle", "Buscar y ver el origen",
     "Buscamos «baches noche charcos» y abrimos el resultado. En el panel de la derecha se ven sus "
     "versiones y su procedencia: vino del grupo de WhatsApp del TT."),
    ("06-grafo", "Grafo",
     "Partiendo del Trabajo Terminal se ven el equipo, la directora, la pregunta de qué detector usar, "
     "las pruebas y las decisiones. Cada color es una familia de objetos."),
    ("07-timeline", "Línea de tiempo",
     "El objetivo del TT tiene tres versiones (agosto, septiembre y noviembre). Ninguna se sobrescribió."),
    ("08-contradicciones", "Contradicciones",
     "El grupo de WhatsApp dice que la evaluación es el 12 de diciembre y el aviso oficial dice del 8 al "
     "10. MindOS lo marca y explica cuál fuente pesa más. Abajo aparece otra: el protocolo contra una "
     "decisión posterior."),
    ("09-razonamiento", "Razonamiento",
     "Por qué se eligió YOLOv8s: la decisión, la evidencia que la respalda (las dos pruebas) y el "
     "episodio del agente que la produjo."),
    ("10-asistente", "Asistente",
     "Le preguntamos qué hay que entregar antes del 10 de diciembre. Responde con lo que hay en la "
     "memoria, avisa la contradicción de fechas y a la derecha enlista las notas que usó."),
    ("11-capturar", "Capturar",
     "Una nota nueva capturada en vivo. Se procesa en segundo plano y unos segundos después ya sale en "
     "la búsqueda."),
    ("12-rutinas", "Rutinas",
     "Las rutinas son tareas que el agente hace solo en un horario. Esta la propuso el asistente, por "
     "eso espera a que el usuario la active."),
]
for i, (name, title, text) in enumerate(shots, 1):
    h3(f"Captura {i}. {title}")
    p(text)
    img(name, f"{title}.", max_h=11)
page_break()

# ======================================================================
# 7. USO DE IA
# ======================================================================
h1("7. Uso de IA")
p(
    "El curso permite usar IA si se referencia, así que lo ponemos aquí. Usamos Claude (Anthropic) en "
    "dos sentidos distintos:"
)
bullets([
    ("Como parte del producto: ", "el asistente de MindOS usa la API de Claude para responder. Eso es una "
                                   "decisión de diseño y está documentada en la arquitectura."),
    ("Como herramienta de trabajo: ", "usamos Claude Code para apoyarnos en la programación, para generar "
                                       "primeros borradores de algunos artefactos a partir del código, para "
                                       "sacar las capturas automáticamente y para armar este documento."),
])
p(
    "Lo generado con IA lo revisamos contra el sistema funcionando. Cada responsable reescribió y "
    "corrigió su parte, y otra persona del equipo la revisó antes de entregarla. [Completar: qué cambió "
    "cada quien y quién revisó cada sección.]"
)

# ======================================================================
# 8. REFERENCIAS
# ======================================================================
h1("8. Referencias")
for ref in [
    "Wiegers, K. y Beatty, J. (2013). Software Requirements, 3.ª ed. Microsoft Press.",
    "Sommerville, I. (2016). Software Engineering, 10.ª ed. Pearson. Cap. 4, Requirements engineering.",
    "Ambler, S. Detailed Business Rule Format. Agile Modeling. https://agilemodeling.com",
    "Brown, S. The C4 model for visualising software architecture. https://c4model.com",
    "Bruegge, B. y Dutoit, A. (2010). Object-Oriented Software Engineering Using UML, Patterns, and Java, 3.ª ed. Pearson. Cap. 6.",
    "Rosenberg, D. y Stephens, M. (2007). Use Case Driven Object Modeling with UML: Theory and Practice. Apress.",
    "Seidl, M., Scholz, M., Huemer, C. y Kappel, G. (2015). UML @ Classroom. Springer.",
    "IEEE (1998). IEEE Std 830-1998, Recommended Practice for Software Requirements Specifications.",
    "Anthropic. Claude (modelo de lenguaje) y Claude Code. https://www.anthropic.com",
]:
    doc.add_paragraph(ref, style="List Bullet")

doc.save(OUT)
print("ok", OUT)
