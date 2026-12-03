"""Arma el documento Word de entregables de MindOS.

    python entregables/documento-word/generar_documento.py

Junta tres cosas:
- Los artefactos de `entregables/borradores/` (la sección «Contenido» de cada uno), pasados a Word
  con `md_a_word.py`. Sus `[[PENDIENTE]]` quedan resaltados y reunidos en el anexo A.
- Las capturas de `capturas/`: las de la consola salen del Dashboard en local con la demo
  cargada (`scripts/dev_stack.py` + `scripts/demo_escom.py`); las `d-*.png` son capturas de
  draw.io con cada diagrama abierto (los archivos están en `drawio/`).
- El manual de usuario, escrito aquí mismo (sección 6).
"""
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

from md_a_word import Pendientes, Render, contenido

HERE = Path(__file__).resolve().parent
CAP = HERE / "capturas"
BORR = HERE.parent / "borradores"
OUT = HERE / "Entregables_MindOS_AyDS.docx"

PAGE_W, PAGE_H = Cm(21.59), Cm(27.94)  # carta
MARGIN_LR, MARGIN_TB = Cm(2.5), Cm(2.2)
MAX_W_CM, MAX_H_CM = 16.0, 19.5
LAND_W_CM, LAND_H_CM = 22.9, 14.0

RESP = {
    "aldo-requerimientos": "Aldo",
    "diego-software": "Diego",
    "israel-infraestructura": "Israel",
    "jenifer-ux": "Jenifer",
}

doc = Document()
pend = Pendientes()

# ---------- estilos base ----------
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.12
for name, size in (("Heading 1", 16), ("Heading 2", 13), ("Heading 3", 11.5), ("Heading 4", 10.5), ("Heading 5", 10.5)):
    h = doc.styles[name]
    h.font.name = "Calibri"
    h.font.size = Pt(size)
    h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")

sec = doc.sections[0]
sec.page_height, sec.page_width = PAGE_H, PAGE_W
sec.left_margin = sec.right_margin = MARGIN_LR
sec.top_margin = sec.bottom_margin = MARGIN_TB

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


def h4(text):
    doc.add_heading(text, level=4)


R = Render(doc, pend)


def p(text, bold_lead=None, italic=False):
    par = doc.add_paragraph()
    if bold_lead:
        par.add_run(bold_lead).bold = True
    R.inline(par, text)
    if italic:
        for r in par.runs:
            r.italic = True
    return par


def bullets(items):
    for it in items:
        par = doc.add_paragraph(style="List Bullet")
        if isinstance(it, tuple):
            par.add_run(it[0]).bold = True
            R.inline(par, it[1])
        else:
            R.inline(par, it)


def pasos(items):
    """Pasos numerados que empiezan en 1 en cada lista."""
    for i, it in enumerate(items, 1):
        par = doc.add_paragraph()
        par.paragraph_format.left_indent = Cm(0.9)
        par.paragraph_format.first_line_indent = Cm(-0.6)
        par.paragraph_format.space_after = Pt(3)
        r = par.add_run(f"{i}.  ")
        r.bold = True
        R.inline(par, it)


def caja(titulo, texto, color="EEF3FA"):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    cell = t.cell(0, 0)
    shade(cell, color)
    par = cell.paragraphs[0]
    par.add_run(titulo + " ").bold = True
    R.inline(par, texto)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def nota(texto):
    caja("Nota.", texto)


def ojo(texto):
    caja("Cuidado.", texto, "FFF4E0")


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
            R.inline(cells[i].paragraphs[0], str(txt), size=9.5)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()
    return t


def _orient(landscape):
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    s.orientation = WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = (PAGE_H, PAGE_W) if landscape else (PAGE_W, PAGE_H)
    s.left_margin = s.right_margin = MARGIN_LR if not landscape else Cm(2.2)
    s.top_margin = s.bottom_margin = MARGIN_TB if not landscape else Cm(2.0)


def img(name, caption, max_h=MAX_H_CM, max_w=MAX_W_CM):
    global fig_n
    path = CAP / f"{name}.png"
    w, h = Image.open(path).size
    width = max_w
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


def diagrama(name, caption, intro=None):
    """Una captura de draw.io en su propia página horizontal, con su lectura arriba."""
    _orient(True)
    if intro:
        p(intro)
    img(name, caption + " Captura de draw.io.", max_h=LAND_H_CM if intro else 15.5, max_w=LAND_W_CM)
    _orient(False)


def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


# Diagramas que vienen como código dentro de los borradores: en el Word va su captura de draw.io.
DIAG_BORRADOR = {
    "b-actores-1": "Actores de sistema y lo que piden a MindOS.",
    "b-mapa-de-caracteristicas-1": "Mapa de características de MindOS.",
    "b-clases-de-codigo-1": "Clases que participan en capturar: petición, puertos y respuesta.",
    "b-clases-de-codigo-2": "Clases del constructor de contexto.",
    "b-clases-de-codigo-3": "Clases del asistente personal.",
    "b-modelo-de-robustez-1": "Diagrama de robustez de CU-01 Capturar.",
    "b-modelo-de-robustez-2": "Diagrama de robustez de CU-03 Preguntar al asistente.",
    "b-modelo-de-robustez-3": "Diagrama de robustez de CU-04 Resolver una aprobación.",
    "b-componentes-1": "Componentes de Memory, Agents y el borde del sistema.",
    "b-estilo-arquitectonico-1": "Estilo arquitectónico: clientes, Gateway, microservicios y adaptadores.",
    "b-modelo-de-ambiente-1": "Modelo de ambiente (System Landscape de MindOS).",
    "b-modelo-de-despliegue-1": "Despliegue: nodo de presentación y nodo objetivo.",
    # La máquina de estados de este borrador no se lee en una página; va el flujo de la consola (5.7).
    "b-flujo-de-navegacion-1": ("d-navegacion", "Flujo de navegación de la consola."),
}


def _diagrama_de(stem):
    def poner(n):
        clave = f"b-{stem}-{n}"
        dato = DIAG_BORRADOR.get(clave)
        if dato is None:
            return
        name, cap = dato if isinstance(dato, tuple) else (clave, dato)
        w, h = Image.open(CAP / f"{name}.png").size
        if h / w > 0.9:
            img(name, cap + " Captura de draw.io.", max_h=17)
        else:
            diagrama(name, cap)
    return poner


def artefacto(ruta, titulo, nivel=2, intro=None):
    """Un borrador completo de `borradores/`, con su responsable."""
    path = BORR / ruta
    resp = RESP[path.parent.name]
    R.diagrama = _diagrama_de(path.stem)
    doc.add_heading(titulo, level=nivel)
    meta = doc.add_paragraph()
    r = meta.add_run(f"Responsable: {resp}  ·  Fuente: entregables/borradores/{ruta}")
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x5F, 0x63, 0x6E)
    if intro:
        p(intro)
    R.render(contenido(path), resp, titulo, base_level=nivel + 1, shade=shade)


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
    ("Documento de artefactos, entregables y manual de usuario", 13, True),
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
        ["0.2", "03/12/2026", "Diego", "Artefactos completos de cada responsable, diagramas en draw.io, manual de usuario "
                                        "en cuatro partes, resultados de pruebas del día y anexo de pendientes."],
        ["0.3", "[fecha]", "[quién]", "[revisión de Aldo, Jenifer e Israel sobre su parte y respuestas del anexo A]"],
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
    "idea cambia, la versión anterior no se borra. Sobre esa memoria hay un agente personal (usa Claude) "
    "que responde preguntas citando las notas de donde saca la respuesta, busca en la web, propone "
    "rutinas que corren solas a una hora y avisa cuando dos cosas que guardaste se contradicen."
)
p(
    "Para la demostración cargamos la memoria de un estudiante ficticio de la ESCOM que está a fin de "
    "semestre (Trabajo Terminal, parciales, beca y servicio social). Todas las capturas de este documento "
    "son del sistema corriendo de verdad en nuestra computadora, con esa memoria cargada. Las personas, "
    "profesores y cifras de la demo son inventados."
)
p("Repositorio: https://github.com/DDamianZR/MindOS")

h2("1.1 Cómo está organizado este documento")
table(
    ["Sección", "Qué trae", "Responsable"],
    [
        ["2. Requerimientos", "Visión, stakeholders, actores, SRS, reglas de negocio, mapa de características y backlog.", "Aldo"],
        ["3. Modelo de análisis", "Ambiente y contexto, casos de uso, CRC, dominio, diccionario de datos, especificación de "
                                  "los cinco casos de uso, comportamiento, algoritmos, navegación y storyboard.", "Aldo, Diego, Israel y Jenifer"],
        ["4. Modelo de diseño", "Estilo arquitectónico, objetos, robustez, interacción, componentes, despliegue y diseño de la GUI.",
         "Israel, Diego y Jenifer"],
        ["5. Implementación y pruebas", "Las clases de código que explicamos y las pruebas, con la corrida del 03/12/2026.", "Diego"],
        ["6. Manual de usuario", "Cómo se usa MindOS, paso a paso y con capturas, en cuatro partes.", "Los cuatro, una parte cada uno"],
        ["7. El producto funcionando", "Las capturas que van en las diapositivas del video.", "Jenifer"],
        ["8 y 9", "Uso de IA y referencias.", "Equipo"],
        ["Anexo A", "Lo que le falta a cada responsable: sus reflexiones y los datos por completar.", "Cada responsable"],
        ["Anexo B", "Los archivos de draw.io de cada diagrama.", "Equipo"],
    ],
    widths=[3.6, 9.4, 3.0],
    caption="Mapa del documento",
)
p("Convenciones de lectura:")
bullets([
    ("Negritas: ", "un botón, una opción del menú o un campo de la consola, tal como aparece en pantalla."),
    ("Comillas latinas «…»: ", "un texto que la consola muestra, copiado tal cual."),
    ("Marcas en amarillo: ", "algo que todavía falta escribir. «Reflexión de …» es una pregunta para que su "
                            "responsable la conteste con sus palabras (anexo A); «Por completar» es un dato que falta."),
    ("Diagramas: ", "se ven en páginas horizontales para que se lean. Cada uno es una captura de draw.io con el "
                    "diagrama abierto; el archivo editable está en el anexo B."),
])
page_break()

# ======================================================================
# 2. REQUERIMIENTOS
# ======================================================================
h1("2. Requerimientos")
p(
    "Todos los artefactos de requerimientos los lleva Aldo. Aquí va cada uno completo, en el formato que "
    "eligió el equipo: visión según Wiegers (con la actividad «Design the Product Box» antes), SRS en IEEE "
    "830 reducido, requerimientos no funcionales con la taxonomía de Sommerville y reglas de negocio con el "
    "formato detallado de Scott Ambler."
)
artefacto("aldo-requerimientos/vision-del-producto.md", "2.1 Visión del producto")
artefacto("aldo-requerimientos/stakeholders.md", "2.2 Definición de stakeholders")
artefacto("aldo-requerimientos/actores.md", "2.3 Definición de actores")
artefacto("aldo-requerimientos/srs.md", "2.4 Especificación de requerimientos de software (SRS)")
artefacto("aldo-requerimientos/reglas-de-negocio.md", "2.5 Reglas de negocio")
artefacto("aldo-requerimientos/mapa-de-caracteristicas.md", "2.6 Características de alto nivel: mapa de características")
artefacto("aldo-requerimientos/backlog-y-tablero.md", "2.7 Gestión del proyecto: backlog y tablero")
page_break()

# ======================================================================
# 3. ANÁLISIS
# ======================================================================
h1("3. Modelo de análisis")
p(
    "Los diagramas los escribimos primero como código (PlantUML y Mermaid), para que estén en la sección "
    "Diagramas de la consola y cambien junto con el sistema. Para este documento importamos cada uno en "
    "draw.io (diagrams.net), que los convierte en figuras editables, y los acomodamos ahí. Las imágenes "
    "son capturas de draw.io con el diagrama abierto; los archivos están en el anexo B."
)

artefacto("israel-infraestructura/modelo-de-ambiente.md", "3.1 Modelo de ambiente")

h2("3.2 Modelo de contexto")
p(
    "Usamos el diagrama de contexto de C4 (Simon Brown). En el centro está MindOS, a la izquierda el "
    "usuario y alrededor los sistemas externos con los que habla: WhatsApp, la API de Claude, Ollama y "
    "los asistentes externos que se conectan por MCP."
)
diagrama("d-contexto-c4", "Diagrama de contexto C4 de MindOS.",
         "Cómo se lee: cada caja es un sistema completo, no un servicio. Las flechas dicen qué se pide y por "
         "qué medio (entre corchetes). El usuario captura y consulta por la consola y por REST; Ollama da los "
         "embeddings; la API de Claude responde; los asistentes externos buscan y capturan por MCP.")

h2("3.3 Características de alto nivel: casos de uso")
p(
    "Para las características de alto nivel, además del mapa de la sección 2.6, hicimos el diagrama general "
    "de casos de uso. Lo dividimos en dos: captura y consulta. Este es el de captura."
)
diagrama("d-casos-de-uso", "Diagrama de casos de uso de captura de conocimiento.",
         "Cómo se lee: el dueño de MindOS y el asistente por MCP inician «Capturar conocimiento». Las "
         "relaciones «include» son pasos que siempre ocurren (registrar procedencia, deduplicar, autoenlazar); "
         "las «extend» solo ocurren con una condición (extraer texto si trae adjunto, detectar contradicciones "
         "si es un hecho o hipótesis). WhatsApp y Ollama son actores de sistema.")

artefacto("diego-software/modelo-crc.md", "3.4 Modelo CRC")

h2("3.5 Modelo de dominio")
p(
    "El modelo de dominio tiene dos partes. El Knowledge Graph guarda lo que se sabe: objetos, versiones, "
    "relaciones y fuentes. El Thinking Graph guarda cómo se llegó a algo: episodios de razonamiento y sus "
    "pasos. La clase que más nos costó definir fue ObjectVersion, porque de ella depende que nada se borre."
)
diagrama("d-clases", "Diagrama de clases del modelo de dominio.",
         "Cómo se lee: CognitiveObject es la identidad estable; cada cambio crea una ObjectVersion que apunta a "
         "la anterior. Source guarda de dónde vino cada versión y Relation une objetos con un tipo (responde, "
         "respalda, decide…). Abajo, ReasoningEpisode y sus pasos forman el Thinking Graph.")

artefacto("aldo-requerimientos/diccionario-de-datos.md", "3.6 Diccionario de datos")
diagrama("d-diccionario", "Diagrama del diccionario de datos.")

h2("3.7 Especificación de requerimientos de los casos de uso")
p(
    "El curso marca esta parte como muy importante. Especificamos cinco casos de uso. Cada uno trae su "
    "texto de caso de uso, las historias de usuario que lo parten, sus pruebas de aceptación, el diseño de "
    "la pantalla y los datos que usa. Las pantallas están en el manual (sección 6)."
)
artefacto("aldo-requerimientos/especificacion-cu-01-capturar.md", "CU-01 Capturar conocimiento", nivel=3)
artefacto("aldo-requerimientos/especificacion-cu-02-buscar.md", "CU-02 Buscar", nivel=3)
artefacto("aldo-requerimientos/especificacion-cu-03-preguntar-asistente.md", "CU-03 Preguntar al asistente", nivel=3)
artefacto("aldo-requerimientos/especificacion-cu-04-resolver-aprobacion.md", "CU-04 Resolver una aprobación", nivel=3)
artefacto("aldo-requerimientos/especificacion-cu-05-programar-rutina.md", "CU-05 Programar una rutina", nivel=3)

h2("3.8 Modelo de comportamiento")
p(
    "Para el comportamiento hicimos diagramas de actividades de los escenarios de los casos de uso y una "
    "máquina de estados del ciclo de vida de un objeto. Un objeto empieza vigente y puede pasar a "
    "reemplazado por una versión nueva o a archivado, pero ningún estado lo elimina."
)
diagrama("d-estados", "Máquina de estados del ciclo de vida de un objeto cognitivo.",
         "Cómo se lee: el estado compuesto «Vigente» agrupa los subestados de la versión (draft, hypothesis, "
         "active, fact…). Una versión nueva regresa al mismo estado con otra versión. «Archivado» oculta el "
         "objeto de la búsqueda, pero existe la transición de regreso (restore). No hay estado final de borrado.")

h2("3.9 Algoritmos")
p(
    "Elegimos diagrama de flujo (ISO 5807) para el turno del asistente, que es el algoritmo más difícil del "
    "sistema: el modelo puede pedir herramientas varias veces antes de responder, y hay que cortar si se "
    "pasa de las rondas permitidas, si la respuesta se corta o si la API falla. Los círculos «A» y «E» son "
    "conectores: «A» regresa a pedir otra respuesta y «E» lleva a revertir el turno."
)
_orient(False)
img("d-algoritmo", "Diagrama de flujo del turno del asistente. Captura de draw.io.", max_h=21)

artefacto("jenifer-ux/flujo-de-navegacion.md", "3.10 Flujo de navegación")
artefacto("jenifer-ux/storyboard.md", "3.11 Storyboard")
diagrama("d-storyboard", "Storyboard: capturar y recuperar.")
page_break()

# ======================================================================
# 4. DISEÑO
# ======================================================================
h1("4. Modelo de diseño")
artefacto("israel-infraestructura/estilo-arquitectonico.md", "4.1 Estilo arquitectónico")
diagrama("d-arquitectura", "Diagrama de microservicios (estilo arquitectónico).",
         "Cómo se lee: Traefik es la única entrada (puertos 80 y 443) y pasa todo al Gateway, que autentica y "
         "reparte a Memory, Agents, Comms y el servidor MCP. PostgreSQL y Redis solo los ven los servicios.")

h2("4.2 Modelo de objetos")
p(
    "El diagrama de objetos muestra un caso concreto: una decisión con dos versiones, su fuente y la "
    "evidencia que la respalda. Nos sirvió para revisar que el modelo de clases sí aguantaba el caso real."
)
diagrama("d-objetos", "Diagrama de objetos de una decisión con versiones.")

artefacto("diego-software/modelo-de-robustez.md", "4.3 Modelo de robustez")

h2("4.4 Modelo de interacción y dinámico")
p(
    "Del análisis de robustez sacamos los diagramas de secuencia y de comunicación. El de secuencia "
    "muestra cómo el Gateway autentica, limita peticiones y reenvía al servicio interno; el de "
    "comunicación, un turno del asistente desde la consola hasta la API de Claude y Memory."
)
diagrama("d-secuencia", "Diagrama de secuencia de autenticación y proxy en el Gateway.")
diagrama("d-comunicacion", "Diagrama de comunicación de un turno del asistente.",
         "Cómo se lee: los números dan el orden de los mensajes. La consola abre el turno (1), el Gateway lo "
         "pasa a Agents (2), Agents le pide la respuesta a Claude (3) y, cuando el modelo pide herramientas, "
         "consulta Memory (5 a 9). Las respuestas regresan como eventos SSE (10 a 12).")

artefacto("israel-infraestructura/componentes.md", "4.5 Componentes de software")
diagrama("d-componentes-c4", "Diagrama de componentes C4 del servicio Memory.")
diagrama("d-componentes", "Diagrama de componentes UML del sistema.")

artefacto("israel-infraestructura/modelo-de-despliegue.md", "4.6 Modelo de despliegue")
diagrama("d-despliegue", "Diagrama de despliegue.")

artefacto("jenifer-ux/diseno-de-gui.md", "4.7 Diseño de la interfaz (GUI)")
page_break()

# ======================================================================
# 5. IMPLEMENTACIÓN Y PRUEBAS
# ======================================================================
h1("5. Implementación y pruebas")
artefacto("diego-software/clases-de-codigo.md", "5.1 Código")
artefacto("diego-software/pruebas.md", "5.2 Pruebas")

h3("Corrida del 03/12/2026")
p(
    "Corrimos las tres suites en la misma máquina de la demo para este documento. Las 21 pruebas "
    "deseleccionadas son las marcadas como «integration», que necesitan Postgres, Redis u Ollama reales."
)
table(
    ["Suite", "Comando", "Resultado"],
    [
        ["Python (todos los servicios)", "`python -m pytest -m \"not integration\" -q`", "342 pasaron, 2 omitidas, 21 deseleccionadas (1 min 38 s)"],
        ["Puente de WhatsApp", "`npm test` dentro de `whatsapp/`", "14 pasaron, 0 fallaron"],
        ["Catálogo de diagramas", "`node scripts/check-diagrams.mjs` dentro de `dashboard/`", "64 generados, 11 existentes, 3 no aplican. Sin problemas."],
    ],
    widths=[3.8, 6.4, 5.8],
    caption="Resultado de las pruebas automáticas",
)
img("pruebas-pytest", "Una corrida de pytest en la terminal.", max_h=8)
p("Y pruebas de aceptación que corrimos a mano sobre el sistema, con la demo cargada:")
table(
    ["Prueba", "Pasos", "Resultado"],
    [
        ["Capturar", "Escribir una nota y pulsar Guardar", "Aparece «Capturado». Pasó."],
        ["Buscar con origen", "Buscar «baches noche charcos» y abrir el resultado", "Se ve que vino de WhatsApp. Pasó."],
        ["Contradicción", "Buscar el tema «TT1 diciembre»", "Aparecen las dos fechas y gana la fuente oficial. Pasó."],
        ["Versiones", "Abrir la línea de tiempo del objetivo del TT", "Se ven las tres versiones. Pasó."],
        ["Asistente con fuentes", "Preguntar qué hay que entregar antes del 10 de diciembre", "Responde y cita las notas. Pasó."],
        ["Investigación web", "Pedir tres artículos de 2023 en adelante sobre baches con YOLO", "Responde con título, año y enlace, y lista las fuentes web. Pasó."],
        ["Rutina propuesta", "Pedir «Recuérdame cada lunes a las 8…»", "Crea la rutina en «Esperan tu visto bueno» sin activarla. Pasó."],
        ["Rutina ejecutada", "Ejecutar «Resumen del domingo»", "Completada en 8,0 s, 917 tokens, 0,052 US$. Pasó."],
    ],
    widths=[3, 6.5, 6.5],
    caption="Pruebas de aceptación",
)

h2("5.3 Repositorio de versiones")
p(
    "El código está en GitHub: https://github.com/DDamianZR/MindOS. Cada integrante trabaja en su rama "
    "y los cambios entran por pull request revisado por otra persona del equipo. El CI de GitHub Actions "
    "corre las pruebas de la sección 5.2 en cada pull request. Le damos acceso a la profesora solo para "
    "revisión."
)
page_break()

# ======================================================================
# 6. MANUAL DE USUARIO
# ======================================================================
h1("6. Manual de usuario")
p(
    "Este manual explica cómo usar MindOS paso a paso. Está en cuatro partes, cada una a cargo de un "
    "integrante según su rol, para que cada quien revise la suya contra el sistema:"
)
table(
    ["Parte", "Tema", "Revisa"],
    [
        ["A", "Primeros pasos: entrar, la portada, el menú, la guía interactiva y capturar.", "Jenifer"],
        ["B", "Consultar la memoria: buscar, grafo, línea de tiempo, contradicciones, razonamiento, siete "
              "preguntas y el asistente.", "Diego"],
        ["C", "Casos de punta a punta: qué me falta, recuérdame algo, por qué decidí, qué pensaba antes, "
              "capturar desde el celular y aprobar acciones.", "Aldo"],
        ["D", "Instalación, arranque, Telegram, MCP, pruebas y solución de problemas.", "Israel"],
    ],
    widths=[1.4, 11.6, 3.0],
    caption="Partes del manual",
)
p(
    "Las capturas son de la consola con la memoria de demostración cargada: la de Damián, un estudiante de "
    "7.º semestre de la ESCOM con el Trabajo Terminal (detección de baches), el parcial de Redes Neuronales, "
    "el proyecto final de PLN, la beca y el servicio social."
)

# ---------------- PARTE A ----------------
h2("Parte A. Primeros pasos")
p("Revisa: Jenifer.", italic=True)

h3("A.1 Qué necesitas")
bullets([
    "Un navegador actual (Chrome, Edge o Firefox). La consola también funciona en el celular como aplicación web.",
    "Que MindOS esté corriendo. Para la materia corre en una laptop; cómo levantarlo está en la parte D.",
    "El usuario y la contraseña. MindOS es de una sola persona: no hay registro ni varias cuentas.",
])
nota("La consola publicada en https://mindos-five.vercel.app es una vista previa: deja ver la portada y "
     "el camino a producción, pero no deja entrar porque no hay un servidor público. Para usar MindOS hay "
     "que correrlo en una computadora (parte D).")

h3("A.2 Entrar")
pasos([
    "Abre la dirección de la consola. En la laptop de la demo es http://localhost:3000.",
    "Si no hay sesión, la consola te lleva sola a **Entrar**.",
    "Escribe tu **Usuario** y tu **Contraseña**. En el arranque local de desarrollo son `admin` y `mindos-dev`.",
    "Pulsa **Entrar**. Mientras valida, el botón dice «Entrando…».",
    "Si los datos son correctos, llegas a **Inicio**. La sesión dura 24 horas; después vuelve a pedir la contraseña.",
])
img("01-login", "Pantalla Entrar.", max_h=10)
table(
    ["Mensaje", "Qué significa", "Qué hacer"],
    [
        ["«Usuario o contraseña incorrectos.»", "Alguno de los dos datos no coincide.", "Revisa mayúsculas y vuelve a escribir la contraseña."],
        ["«No se pudo conectar con MindOS. Revisa que el Gateway esté en marcha.»", "La consola no encuentra los servicios.",
         "Revisa que la terminal de `dev_stack.py` siga abierta (parte D)."],
        ["«Esta es una vista previa de la consola.»", "Estás en la versión publicada en Vercel.", "Usa la consola de la laptop."],
    ],
    widths=[5.5, 4.5, 6],
    caption="Mensajes al entrar",
)

h3("A.3 La portada (Inicio)")
p("Inicio resume tu memoria y lo que ha hecho el agente. De arriba a abajo:")
pasos([
    "**La banda oscura** con el título «Todo lo que sabes, con su porqué.» y dos botones: **Preguntar** "
    "(abre el asistente) y **Capturar algo** (abre Capturar).",
    "**Las cifras:** nodos en tu memoria y sus versiones, contradicciones encontradas, turnos del asistente "
    "con su costo estimado, y lo nuevo de los últimos 30 días.",
    "**Qué hay en tu memoria:** barras por tipo (nota, decisión, tarea, aprendizaje, hecho, persona, "
    "proyecto…) y por origen (CLI, PDF, WhatsApp, API, audio, imagen, web). **Ver como tabla** muestra los "
    "números exactos.",
    "**Actividad de los últimos 30 días:** una barra por día con lo que se capturó.",
    "**El agente** y **Pensamiento reciente:** las últimas decisiones y aprendizajes, con un enlace a su razonamiento.",
])
img("02-inicio", "Inicio: la banda con los botones y las cifras.", max_h=10)
img("03-inicio-cifras", "Inicio: qué hay en la memoria y la actividad de 30 días.", max_h=10)
nota("Si la memoria está vacía, Inicio dice «Tu memoria está vacía» y ofrece «Capturar la primera nota». "
     "En el arranque local pasa cada vez que se reinician los servicios: hay que volver a cargar la demo (parte D).")

h3("A.4 El menú")
p("El menú de arriba agrupa la consola por lo que vienes a hacer:")
table(
    ["Menú", "Opciones", "Para qué"],
    [
        ["Inicio", "—", "La portada."],
        ["Asistente", "—", "Conversar con tu memoria y con la web (parte B.7)."],
        ["Memoria", "Buscar · Grafo · Línea de tiempo · Capturar", "Encontrar, ver conexiones, ver versiones y guardar."],
        ["Pensamiento", "Razonamiento · Siete preguntas · Contradicciones", "Ver por qué se decidió algo y dónde te contradices."],
        ["Agentes", "Rutinas · Aprobaciones", "Lo que el agente hace solo y lo que espera tu visto bueno."],
        ["Diagramas", "—", "El catálogo de diagramas del sistema."],
    ],
    widths=[2.8, 6.2, 7],
    caption="Menú de la consola",
)
p(
    "A la derecha están **Capturar** y **Preguntar**, que llevan directo a esas pantallas, y un círculo con "
    "las iniciales del usuario: ahí está **Cerrar sesión**. En el celular el menú se abre con el botón de "
    "la esquina y se cierra con **Cerrar menú** o con la tecla Escape."
)
img("16-diagramas", "Diagramas: el catálogo con sus filtros por categoría.", max_h=10)
p(
    "La página **Producción** (http://localhost:3000/produccion, también pública en Vercel) explica cómo "
    "quedaría MindOS en un servidor: las etapas, cuáles están en curso o pendientes y los diagramas del "
    "despliegue objetivo. El botón **Entrar** lleva a la pantalla de inicio de sesión."
)
img("17-produccion", "Producción: el camino de la PC al servidor.", max_h=10)

h3("A.5 La guía interactiva")
p(
    "Para presentar MindOS hay una guía que lleva el recorrido paso a paso. Se abre agregando `?guia=1` a la "
    "dirección de Inicio: http://localhost:3000/inicio?guia=1."
)
pasos([
    "El panel aparece abajo a la derecha con el número de paso («Guía · paso 1 de 12»).",
    "Cada paso dice qué hacer y, en ámbar, **Di esto**: la frase para el público.",
    "**Siguiente** y **Anterior** (o las flechas ← →, o un control de presentación) abren cada vista ya "
    "preparada: la búsqueda hecha, la nota abierta, el grafo dibujado, la pregunta escrita.",
    "Un aro morado marca en pantalla lo que hay que señalar.",
    "**Ocultar** deja el panel como una píldora en la esquina; **Cerrar** lo quita. `?guia=0` también lo cierra.",
    "Si te sales de la vista de un paso, el panel dice «Saliste de la vista de este paso» y ofrece **Volver a ella**.",
])
img("14-guia", "La guía interactiva en el paso 1.", max_h=10)
nota("La guía no envía nada por ti: la pregunta del asistente y la nota de Capturar quedan escritas y las "
     "envías tú, para que el público vea el clic. Recuerda el paso aunque recargues la página.")

h3("A.6 Capturar una nota, foto, PDF o audio")
pasos([
    "Pulsa **Capturar** (arriba a la derecha) o ve a **Memoria → Capturar**.",
    "En **Nota** escribe la idea tal como te llegó. Ejemplo: «La Dra. Ríos pidió agregar una sección de "
    "trabajos relacionados con al menos 10 artículos de 2023 en adelante».",
    "Si quieres, en **Archivo** adjunta una foto, un PDF o un audio. MindOS saca el texto (lectura de la "
    "imagen o transcripción del audio) y lo guarda con la nota.",
    "Pulsa **Guardar**.",
    "Aparece «Capturado (id …). Se procesará en segundo plano.». En unos segundos ya sale en **Buscar**.",
])
img("11-capturar", "Capturar, después de guardar una nota.", max_h=10)
table(
    ["Situación", "Qué pasa"],
    [
        ["Sin internet", "La nota se queda en una cola del navegador y se envía sola cuando vuelve la conexión. El aviso lo dice."],
        ["La nota es casi igual a otra (92 % o más)", "Se guarda y queda enlazada a la original como casi duplicado; no se pierde ninguna."],
        ["Archivo de más de 10 MiB", "Se rechaza. Divide el archivo o captura solo la parte importante."],
        ["Adjunto sin texto y sin nota", "No se crea nada, porque no hay qué guardar."],
    ],
    widths=[5, 11],
    caption="Casos especiales al capturar",
)
nota("MindOS nunca borra lo capturado. Si algo ya no sirve, se archiva: deja de salir en la búsqueda pero "
     "sigue en el historial y se puede restaurar.")

# ---------------- PARTE B ----------------
h2("Parte B. Consultar la memoria")
p("Revisa: Diego.", italic=True)

h3("B.1 Buscar")
pasos([
    "Ve a **Memoria → Buscar**.",
    "En **Qué buscas** escribe unas palabras o una frase. Ejemplos de la demo: `examen redes neuronales`, "
    "`baches noche charcos`, `beca`.",
    "En **Cuántos** elige cuántos resultados quieres (de 1 a 20).",
    "Pulsa **Buscar**.",
    "Cada resultado trae su título, su tipo (nota, idea, observación, pregunta…), un resumen y cuatro datos: "
    "**coincidencia** (qué tanto se parece a lo que buscaste), **confianza**, **importancia** y estado.",
])
img("04-buscar", "Buscar: resultados para «examen redes neuronales».", max_h=10)
p("Para ver el detalle, haz clic en un resultado. Se abre un panel a la derecha con:")
bullets([
    ("El identificador ", "del objeto (se copia para usarlo en Grafo, Línea de tiempo o Razonamiento)."),
    ("Versiones: ", "cada versión con su fecha, autor, confianza e importancia."),
    ("Procedencia: ", "de dónde vino cada versión. En la demo, «baches noche charcos» vino del grupo de WhatsApp del TT."),
    ("Ver cómo llegué a esto: ", "abre el razonamiento del objeto."),
])
img("05-buscar-detalle", "Buscar con el panel de detalle abierto.", max_h=10)
nota("En el arranque local la búsqueda es por palabras compartidas, no por sinónimos: usa palabras que "
     "aparezcan en la nota. Con Ollama encendido y `EMBEDDING_PROVIDER=ollama` pasa a buscar por significado.")

h3("B.2 Grafo")
pasos([
    "Copia el identificador de un objeto desde Buscar (por ejemplo, «Trabajo Terminal: detección de baches…»).",
    "Ve a **Memoria → Grafo** y pégalo en **Identificador**.",
    "En **Alcance** elige **Un paso** (solo vecinos directos) o **Dos pasos** (vecinos de los vecinos).",
    "Pulsa **Explorar**.",
    "Cada nodo es un objeto; el color dice su familia (**Memoria**, **Pensamiento**, **Agente**, "
    "**Actividad**). Las líneas son relaciones con tipo: responde, respalda, decide…",
])
img("06-grafo", "Grafo a dos pasos alrededor del Trabajo Terminal.", max_h=10)

h3("B.3 Línea de tiempo")
pasos([
    "En Buscar, busca `objetivo trabajo terminal` y copia el identificador de «Objetivo general del Trabajo Terminal».",
    "Ve a **Memoria → Línea de tiempo**, pégalo en **Identificador** y pulsa **Cargar**.",
    "Aparecen sus **Versiones** en orden. En la demo son tres: una app genérica (agosto), video propio de la "
    "CDMX (septiembre) y tiempo real preentrenando con RDD2022 (noviembre).",
    "Mueve el control de fecha para ver qué decía la memoria en un momento dado («as-of»).",
])
img("07-timeline", "Línea de tiempo con las tres versiones del objetivo del TT.", max_h=10)
nota("Las tres versiones de la demo quedaron guardadas con segundos de diferencia, porque la API no deja "
     "fechar hacia atrás. El mes de cada una va escrito en su texto.")

h3("B.4 Contradicciones")
pasos([
    "Ve a **Pensamiento → Contradicciones**.",
    "**Revisar lo reciente → Revisar ahora** compara lo que guardaste hace poco con lo que ya había.",
    "En **Buscar por tema** escribe un tema (por ejemplo `TT1 diciembre` o `protocolo dataset`) y pulsa **Buscar**.",
    "Cada tarjeta muestra las dos afirmaciones enfrentadas, la confianza de cada una y la explicación de cuál pesa más.",
])
img("08-contradicciones", "Contradicciones: la fecha de TT1 y el protocolo contra una decisión posterior.", max_h=13)
p(
    "En la demo salen dos: el grupo de WhatsApp dice que la evaluación de TT1 es el 12 de diciembre y el "
    "correo oficial de la CATT dice del 8 al 10 (gana el oficial, confianza 0.95 contra 0.6); y el protocolo "
    "registrado promete un dataset 100 % propio, pero en noviembre se decidió preentrenar con RDD2022."
)
nota("Solo los hechos y las hipótesis pueden contradecirse. Una idea o una nota no generan contradicciones.")

h3("B.5 Razonamiento: por qué se decidió algo")
pasos([
    "Ve a **Pensamiento → Razonamiento**. También se llega desde **Ver cómo llegué a esto** en Buscar o "
    "desde **Pensamiento reciente** en Inicio.",
    "Pega el identificador del nodo (en la demo, «Decisión: YOLOv8s como detector del TT») y pulsa **Explicar**.",
    "Arriba sale la decisión con su motivo (23 FPS contra 4 FPS; solo 3 puntos de mAP de diferencia).",
    "**Evidencia de respaldo** lista las pruebas y fichas que la sostienen.",
    "**Episodios que lo produjeron o citaron** muestra los pasos del agente: planear, buscar, revisar y concluir.",
])
img("09-razonamiento", "Razonamiento de la decisión YOLOv8s.", max_h=14)

h3("B.6 Siete preguntas")
p("**Pensamiento → Siete preguntas** tiene una tarjeta por cada pregunta que la memoria sabe contestar:")
table(
    ["Tarjeta", "Pregunta que contesta"],
    [
        ["1 En una fecha", "¿Qué pensaba en una fecha sobre un tema?"],
        ["2 Ideas similares", "¿Qué otras ideas se parecen a esta?"],
        ["3 Decisiones", "¿Qué decidí sobre un tema y por qué?"],
        ["4 Respaldo", "¿Qué evidencia sostiene esto?"],
        ["5 Contradicciones", "¿Dónde me contradigo?"],
        ["6 Patrones", "¿Qué se repite en lo que guardo?"],
        ["7 Conclusión", "¿Cómo llegué a esta conclusión?"],
    ],
    widths=[4, 12],
    caption="Las siete preguntas",
)
pasos([
    "Elige una tarjeta. Por ejemplo **1 En una fecha**.",
    "Llena sus campos: en este caso **Tema** (`trabajo terminal`) y **Fecha y hora** (antes de la asesoría de noviembre).",
    "Pulsa **Preguntar**. La respuesta sale de la memoria tal como estaba en esa fecha.",
])
img("15-siete-preguntas", "Siete preguntas, con la tarjeta «En una fecha».", max_h=10)

h3("B.7 El asistente")
pasos([
    "Pulsa **Preguntar** o ve a **Asistente**.",
    "Escribe en «Pregunta a tu memoria o dicta una nota». **Enter** envía; **Mayús + Enter** hace un salto de línea.",
    "La respuesta aparece mientras se escribe. Las frases subrayadas son enlaces a la nota de donde salió el dato.",
    "En el margen derecho, **De tu memoria** lista las notas que usó y **Qué consultó** las herramientas que llamó. "
    "Si buscó en internet, aparece **De la web** con cada fuente.",
    "Para empezar otro tema, pulsa **Conversación nueva**. La anterior se guarda.",
])
img("10-asistente", "El asistente respondiendo qué hay que entregar antes del 10 de diciembre.", max_h=10)
p("Preguntas que funcionan bien con la demo:")
bullets([
    "«¿Qué tengo que entregar antes del 10 de diciembre?»",
    "«Hazme tres preguntas tipo examen con lo que entra en el parcial de Redes Neuronales.»",
    "«¿Por qué elegimos YOLOv8s y qué riesgo queda pendiente?»",
    "«¿Me conviene más la maestría en el CIC o trabajar? Usa lo que tengo anotado.»",
    "«Anota esto: …» para que guarde algo en la memoria.",
])
h4("Investigar en la web")
pasos([
    "Pídele algo que no esté en tu memoria, con el detalle que necesites. Ejemplo: «Busca tres artículos de 2023 "
    "en adelante sobre detección de baches con YOLO para mi sección de trabajos relacionados. Dame título, año "
    "y enlace de cada uno».",
    "El asistente busca, lee las fuentes y responde con la lista y sus enlaces.",
    "En el margen aparece **De la web** con cada sitio consultado.",
    "Si te sirve, pídele «Guárdalo en mi memoria» para que quede como nota con su origen web.",
])
img("v-asistente-web-pregunta", "La pregunta de investigación escrita en el asistente.", max_h=9)
img("v-asistente-web", "La respuesta con los artículos y el margen «De la web».", max_h=9)
ojo("Cada respuesta del asistente usa la API de Claude y cuesta unos centavos de dólar; la portada lleva la "
    "cuenta en «Turnos del asistente». Sin la clave de la API, el asistente contesta en «modo demostración».")

# ---------------- PARTE C ----------------
h2("Parte C. Casos de punta a punta")
p("Revisa: Aldo.", italic=True)
p(
    "Esta parte junta las pantallas de las partes A y B en tareas completas, como las haría un estudiante "
    "a fin de semestre. Cada caso dice qué quieres lograr, los pasos y cómo sabes que salió bien."
)

h3("C.1 «¿Qué me falta para el TT1?»")
p("Objetivo: saber qué falta entregar y si hay fechas que no cuadran.", italic=True)
pasos([
    "Abre **Asistente** y pregunta: «¿Qué me falta para el TT1?».",
    "Lee la respuesta: dice qué falta del documento (capítulo de resultados preliminares, firma de la Dra. Ríos) "
    "y de la presentación de 15 minutos.",
    "Abre las notas citadas en el margen para comprobar de dónde salió cada punto.",
    "Si la respuesta menciona una fecha en conflicto, ve a **Pensamiento → Contradicciones**, busca "
    "`TT1 diciembre` y revisa cuál fuente pesa más.",
])
p("Sale bien si: cada punto de la respuesta tiene una nota detrás y la contradicción de fechas aparece con su explicación.")

h3("C.2 «Recuérdame cada lunes qué tengo que entregar»")
p("Objetivo: que el agente trabaje solo a una hora fija, pero solo cuando tú lo apruebes.", italic=True)
pasos([
    "En **Asistente** escribe: «Recuérdame cada lunes a las 8 de la mañana qué tengo que entregar esa semana».",
    "El asistente responde que creó la rutina «Resumen semanal de entregas», con su horario y la zona horaria, "
    "y aclara: «Todavía no está activa». Aparece la etiqueta **Rutina propuesta** y el enlace **Revisarla en Rutinas**.",
    "Ve a **Agentes → Rutinas**. En **Esperan tu visto bueno** está la rutina con «Propuesta por el asistente», "
    "su instrucción completa y el horario «cada lunes a las 08:00».",
    "Lee la instrucción. Si estás de acuerdo pulsa **Activar**; si no, **Archivar**.",
    "Ya activa, pasa a **Tus rutinas** con su próxima ejecución, la última, el costo hasta ahora y el costo estimado al mes.",
])
img("v-asistente-rutina-pregunta", "La petición de la rutina en el asistente.", max_h=9)
img("v-asistente-rutina", "El asistente propone la rutina y avisa que no está activa.", max_h=9)
img("v-rutina-pendiente", "Rutinas: la propuesta espera el visto bueno.", max_h=9)
img("v-rutinas-ejecutada", "Tus rutinas: horario, próxima ejecución, costo y botones de cada rutina activa.", max_h=10)
p("Para ver qué hizo una rutina:")
pasos([
    "En **Tus rutinas**, abre **Ver ejecuciones** en la tarjeta.",
    "Cada ejecución trae su fecha, su estado («Completada»), la duración, los tokens y el costo. En la demo, "
    "«Resumen del domingo» tardó 8,0 s, usó 917 tokens y costó 0,052 US$.",
    "Debajo está el texto que dejó el agente: la lista de la semana y las contradicciones que encontró.",
])
img("v-rutina-resultado", "La ejecución de «Resumen del domingo» con su resultado.", max_h=9)
table(
    ["Botón", "Qué hace"],
    [
        ["Ejecutar ahora", "La corre en ese momento, sin esperar la hora. Gasta saldo de la API."],
        ["Pausar", "Deja de correr a su hora hasta que la reanudes."],
        ["Archivar", "La quita de la lista. Pregunta antes de hacerlo."],
        ["Nueva rutina", "Crear una rutina a mano: nombre, instrucción y **Cuándo** (horarios comunes u horario "
                         "personalizado). Las creadas a mano nacen activas."],
    ],
    widths=[3.5, 12.5],
    caption="Botones de una rutina",
)
nota("Las rutinas que propone el asistente nunca corren hasta que una persona las activa. Esa es la regla "
     "de negocio RN-07 y la prueba el CU-05.")

h3("C.3 «¿Por qué decidí YOLOv8s?»")
pasos([
    "En **Buscar** escribe `detector baches` y abre «Decisión: YOLOv8s como detector del TT».",
    "Pulsa **Ver cómo llegué a esto**.",
    "En **Razonamiento** revisa el motivo y la **Evidencia de respaldo** (las dos pruebas y la ficha de YOLOv8).",
    "Para ver otras decisiones del mismo tema usa **Pensamiento → Siete preguntas → 3 Decisiones** con el tema "
    "`detector baches`. Otras de la demo: `BETO mBERT` (PLN) y `GPU laboratorio Colab`.",
])
p("Sale bien si: la decisión trae su motivo y al menos una evidencia enlazada.")

h3("C.4 «¿Qué pensaba antes de la asesoría?»")
pasos([
    "Busca `objetivo trabajo terminal` y copia el identificador del objetivo.",
    "En **Línea de tiempo**, carga ese identificador y mueve la fecha a octubre: se ve la versión de septiembre.",
    "Otra forma: **Siete preguntas → 1 En una fecha** con el tema `trabajo terminal` y una fecha de octubre.",
])

h3("C.5 Capturar y preguntar desde el celular (Telegram)")
p(
    "Si el canal de Telegram está configurado (parte D.6), el bot de MindOS habla con la misma memoria que "
    "la consola. No necesita abrir ningún puerto de la laptop."
)
pasos([
    "Abre el chat del bot en Telegram.",
    "Escribe una pregunta («¿Qué me falta para el TT1?») o pide que guarde algo («Guarda que la Dra. Ríos pidió…»).",
    "El bot contesta con las mismas herramientas y fuentes que el asistente de la consola; las fuentes van al final.",
    "`/nueva` empieza otra conversación y `/ayuda` muestra los comandos.",
    "Lo que guardes aparece en **Buscar** de la consola con la misma búsqueda.",
])
nota("Por ahora el bot solo lee texto: a las fotos y notas de voz responde con un aviso. Solo contesta a las "
     "cuentas autorizadas; a cualquier otra solo le dice su número de usuario.")

h3("C.6 Aprobar o rechazar una acción del agente")
pasos([
    "Cuando el agente quiere hacer algo delicado, se detiene y deja la acción en **Agentes → Aprobaciones**.",
    "Cada acción dice qué quiere hacer el agente y por qué.",
    "Pulsa **Aprobar** para que siga o **Rechazar** para cancelarla. **Actualizar** vuelve a consultar la bandeja.",
    "Si no hay nada pendiente, la pantalla dice «No hay nada esperando tu aprobación.».",
])
img("13-aprobaciones", "Aprobaciones sin acciones pendientes.", max_h=8)

# ---------------- PARTE D ----------------
h2("Parte D. Instalación, operación y solución de problemas")
p("Revisa: Israel.", italic=True)

h3("D.1 Requisitos")
table(
    ["Qué", "Versión", "Para qué"],
    [
        ["Git", "Cualquiera reciente", "Bajar el repositorio."],
        ["Python", "3.12 o más reciente", "Los servicios: Gateway, Memory, Agents, Comms y Telegram."],
        ["Node.js", "20 o más reciente", "La consola (Next.js)."],
        ["Windows con PowerShell", "—", "Los comandos de este manual son de PowerShell."],
        ["Docker, PostgreSQL, Redis", "No hacen falta", "El arranque local guarda todo en memoria."],
        ["Ollama", "Opcional", "Búsqueda por significado en vez de por palabras."],
    ],
    widths=[4.2, 3.8, 8],
    caption="Requisitos del arranque local",
)

h3("D.2 Instalar (una sola vez)")
pasos([
    "Baja el repositorio: `git clone https://github.com/DDamianZR/MindOS.git` y entra con `cd MindOS`.",
    "Crea el entorno de Python: `python -m venv .venv` y actívalo con `.venv\\Scripts\\Activate.ps1`.",
    "Instala los paquetes compartidos: `pip install -e ./schemas -e ./common -e ./mcp_server`.",
    "Instala los servicios: `pip install -r memory/requirements.txt -r agents/requirements.txt -r "
    "gateway/requirements.txt -r comms/requirements.txt -r telegram/requirements.txt`.",
    "Instala la consola: `npm --prefix dashboard install`.",
])

h3("D.3 Configurar (opcional)")
p("Sin configurar nada, MindOS arranca y el asistente contesta en modo demostración. Para usar Claude:")
pasos([
    "Crea en la raíz del repositorio un archivo `.env` con una sola línea: `ANTHROPIC_API_KEY=` seguida de la clave.",
    "No subas el `.env` al repositorio ni compartas la clave por chat o en capturas. El `.gitignore` ya lo excluye.",
])
ojo("No copies `.env.example` como `.env` para el arranque local. Ese archivo está pensado para el servidor "
    "con PostgreSQL: trae `AGENTS_STORE=postgres`, y el servicio de agentes no arranca sin base de datos.")
table(
    ["Variable", "Para qué", "Ejemplo"],
    [
        ["ANTHROPIC_API_KEY", "Clave de la API de Claude. Sin ella, modo demostración.", "(la clave)"],
        ["MINDOS_OWNER_NAME", "Tu nombre, para que el asistente sepa con quién habla.", "Damián"],
        ["ASSISTANT_EFFORT", "Cuánto razona el chat antes de responder.", "low, medium o high"],
        ["ROUTINES_TIMEZONE", "Zona horaria de las rutinas.", "America/Mexico_City"],
        ["TELEGRAM_BOT_TOKEN", "Token del bot de Telegram. Vacío = canal apagado.", "(el token de @BotFather)"],
        ["TELEGRAM_ALLOWED_USER_IDS", "Números de usuario de Telegram que pueden usar el bot, separados por comas.", "123456789"],
        ["EMBEDDING_PROVIDER", "`lexical` (por palabras, el de por defecto en local) u `ollama` (por significado).", "ollama"],
    ],
    widths=[4.6, 7.4, 4],
    caption="Variables útiles en el arranque local",
)

h3("D.4 Levantar MindOS")
p("Abre tres terminales en la carpeta `MindOS`, con el entorno activado (`.venv\\Scripts\\Activate.ps1`):")
table(
    ["Terminal", "Comando", "Qué hace"],
    [
        ["1", "`python scripts/dev_stack.py`", "Levanta los cuatro servicios (y Telegram si hay token). Déjala abierta."],
        ["2", "`npm --prefix dashboard run dev`", "Levanta la consola en http://localhost:3000. Déjala abierta."],
        ["3", "`python scripts/demo_escom.py`", "Carga la memoria de demostración. Tarda 4 o 5 minutos; espera a que termine."],
    ],
    widths=[1.8, 6, 8.2],
    caption="Arranque en tres terminales",
)
table(
    ["Puerto", "Servicio"],
    [
        ["3000", "Consola (Next.js)"],
        ["8000", "Gateway: la única puerta; autentica y reparte"],
        ["8001", "Memory: la memoria, la búsqueda y las contradicciones"],
        ["8002", "Agents: el asistente, las rutinas y las aprobaciones"],
        ["8003", "Comms: la captura desde los canales"],
    ],
    widths=[2.5, 13.5],
    caption="Puertos del arranque local",
)
nota("Todo vive en memoria. Si cierras la terminal 1 se pierde la memoria de demostración y hay que volver a "
     "correr la terminal 3. No cargues también `dev_stack.py seed`: son notas que no van con el personaje.")

h3("D.5 Apagar")
pasos([
    "En la terminal 2 pulsa Ctrl+C para detener la consola.",
    "En la terminal 1 pulsa Ctrl+C para detener los servicios.",
])

h3("D.6 Configurar Telegram")
pasos([
    "En Telegram abre @BotFather, envía `/newbot` y sigue las preguntas. Te da un token.",
    "Ponlo en el `.env` como `TELEGRAM_BOT_TOKEN=` y reinicia la terminal 1. Debe decir «Canal de Telegram: en marcha».",
    "Escríbele al bot. Como aún no estás autorizado, te responde con tu número de usuario.",
    "Ponlo en el `.env` como `TELEGRAM_ALLOWED_USER_IDS=` (varios, separados por comas) y reinicia la terminal 1.",
    "Vuelve a escribirle: ahora contesta como el asistente.",
])
nota("El canal le pregunta a Telegram por mensajes nuevos (long polling), así que funciona detrás de cualquier "
     "red y no expone la laptop a internet.")

h3("D.7 Conectar otro asistente por MCP")
p(
    "MindOS puede servir de memoria a otro asistente (Claude Desktop, Claude Code o cualquier cliente MCP). "
    "En la configuración MCP del cliente agrega:"
)
code = doc.add_paragraph()
code.paragraph_format.left_indent = Cm(0.6)
rc = code.add_run(
    '{\n  "mcpServers": {\n    "mindos": {\n      "command": "python",\n'
    '      "args": ["-m", "mindos_mcp.main", "--transport", "stdio"],\n'
    '      "cwd": "C:/ruta/a/MindOS/mcp_server",\n'
    '      "env": { "GATEWAY_URL": "http://localhost:8000", "MINDOS_API_KEY": "la llave del Gateway" }\n'
    "    }\n  }\n}"
)
rc.font.name = "Consolas"
rc.font.size = Pt(8.5)
table(
    ["Herramienta", "Qué hace"],
    [
        ["mindos_search", "Busca en la memoria y devuelve citas."],
        ["mindos_ingest", "Captura algo nuevo (título, contenido, tipo y origen)."],
        ["mindos_context", "Arma el contexto de un tema: lo parecido más sus conexiones, con citas."],
        ["mindos_ask_cognitive", "Hace las preguntas de la parte B.6."],
        ["mindos_explain", "Explica cómo se llegó a una conclusión."],
    ],
    widths=[4.2, 11.8],
    caption="Herramientas que MindOS ofrece por MCP",
)

h3("D.8 Correr las pruebas")
pasos([
    "Pruebas de Python: `python -m pytest -m \"not integration\" -q` en la raíz.",
    "Pruebas del puente de WhatsApp: `npm test` dentro de `whatsapp/`.",
    "Revisión del catálogo de diagramas: `node scripts/check-diagrams.mjs` dentro de `dashboard/`.",
    "Los resultados del 03/12/2026 están en la sección 5.2.",
])

h3("D.9 Si algo falla")
table(
    ["Qué pasa", "Causa probable", "Qué hacer"],
    [
        ["Inicio dice que la memoria está vacía", "Se reiniciaron los servicios", "Corre otra vez `python scripts/demo_escom.py`."],
        ["«No se pudo conectar con MindOS» al entrar", "La terminal 1 no corre o falló", "Revisa su salida y vuelve a levantarla."],
        ["El asistente contesta en «modo demostración»", "No hay `ANTHROPIC_API_KEY` en el `.env`", "Agrega la clave y reinicia la terminal 1."],
        ["El servicio de agentes no arranca", "Copiaste `.env.example` como `.env`", "Deja en el `.env` solo las variables de la tabla de D.3."],
        ["La búsqueda no encuentra algo", "La búsqueda local es por palabras", "Usa palabras de la nota (`baches`, `beca`, `parcial`)."],
        ["Diagramas o Producción dan error por `mermaid`", "Faltan dependencias de la consola", "`npm --prefix dashboard install` y reinicia la terminal 2."],
        ["Un puerto está ocupado", "Otra copia sigue corriendo", "Ciérrala o reinicia la laptop."],
        ["Cada captura tarda unos segundos", "El arranque local no tiene Redis", "Es normal en local; con Docker Compose no pasa."],
        ["La guía dice «No encontré…»", "La demo no está cargada", "Corre `demo_escom.py` y vuelve a pulsar **Siguiente**."],
    ],
    widths=[4.8, 4.6, 6.6],
    caption="Solución de problemas",
)

h3("D.10 Problemas conocidos")
p("Los encontramos al preparar este documento y siguen abiertos:")
bullets([
    ("Texto técnico al inicio de una respuesta: ", "a veces la respuesta del asistente empieza con «Returns JSON "
     "string.», que es texto interno de una herramienta."),
    ("Formato sin aplicar en las rutinas: ", "el resultado de una ejecución muestra los asteriscos del formato "
     "(`**`) en lugar de negritas."),
    ("Telegram solo texto: ", "las fotos y las notas de voz reciben un aviso en lugar de guardarse."),
    ("Sin servidor público: ", "la versión de Vercel es una vista previa y no deja entrar."),
])
page_break()

# ======================================================================
# 7. PRODUCTO FUNCIONANDO
# ======================================================================
h1("7. El producto funcionando")
artefacto("jenifer-ux/capturas-y-diapositivas.md", "7.1 Plan de capturas y diapositivas")
h2("7.2 Las capturas")
p(
    "Estas son las capturas que van en las diapositivas del video, en el orden de la demo: entrar, ver la "
    "memoria, buscar, ver conexiones, ver cómo cambió una idea, detectar contradicciones, explicar una "
    "decisión, preguntarle al asistente, capturar y programar rutinas."
)
shots = [
    ("01-login", "Inicio de sesión", "Es la única pantalla sin sesión. El sistema es de un solo usuario."),
    ("02-inicio", "Inicio", "Cuántos objetos hay en la memoria, cuántas contradicciones encontró, cuántos turnos "
                            "lleva el asistente y lo nuevo de los últimos 30 días."),
    ("05-buscar-detalle", "Buscar y ver el origen", "«baches noche charcos» y su procedencia: vino del grupo de WhatsApp del TT."),
    ("06-grafo", "Grafo", "El Trabajo Terminal con el equipo, la directora, las pruebas y las decisiones."),
    ("07-timeline", "Línea de tiempo", "El objetivo del TT con sus tres versiones; ninguna se sobrescribió."),
    ("08-contradicciones", "Contradicciones", "La fecha de TT1 (12 contra 8–10 de diciembre) y el protocolo contra una decisión posterior."),
    ("09-razonamiento", "Razonamiento", "Por qué se eligió YOLOv8s: la decisión, su evidencia y el episodio del agente."),
    ("10-asistente", "Asistente", "Qué hay que entregar antes del 10 de diciembre, con las notas que usó."),
    ("11-capturar", "Capturar", "Una nota capturada en vivo; unos segundos después ya sale en la búsqueda."),
    ("12-rutinas", "Rutinas", "Una rutina propuesta por el asistente, esperando a que el usuario la active."),
]
for i, (name, title, text) in enumerate(shots, 1):
    h3(f"Captura {i}. {title}")
    p(text)
    img(name, f"{title}.", max_h=10)
page_break()

# ======================================================================
# 8. USO DE IA
# ======================================================================
h1("8. Uso de IA")
p(
    "El curso permite usar IA si se referencia, así que lo ponemos aquí. Usamos Claude (Anthropic) en "
    "dos sentidos distintos:"
)
bullets([
    ("Como parte del producto: ", "el asistente de MindOS usa la API de Claude para responder, investigar en la "
                                   "web y ejecutar rutinas. Es una decisión de diseño documentada en la arquitectura."),
    ("Como herramienta de trabajo: ", "usamos Claude Code para apoyarnos en la programación; para generar los "
                                       "primeros borradores de los artefactos a partir del código (los de "
                                       "`entregables/borradores/`, que así lo dicen en su encabezado); para pasar el "
                                       "código de los diagramas a draw.io y capturarlos; para sacar las capturas de la "
                                       "consola; y para armar este documento, incluido el manual de usuario."),
])
p(
    "Lo generado con IA lo revisamos contra el sistema funcionando. Las preguntas marcadas como «Reflexión» "
    "no las contestó la IA: son para que cada responsable escriba con sus palabras qué decidió y qué "
    "cambiaría (anexo A). [Completar: qué cambió cada quien y quién revisó cada sección.]"
)

# ======================================================================
# 9. REFERENCIAS
# ======================================================================
h1("9. Referencias")
for ref in [
    "Wiegers, K. y Beatty, J. (2013). Software Requirements, 3.ª ed. Microsoft Press.",
    "Sommerville, I. (2016). Software Engineering, 10.ª ed. Pearson. Cap. 4, Requirements engineering.",
    "Ambler, S. Detailed Business Rule Format. Agile Modeling. https://agilemodeling.com",
    "Brown, S. The C4 model for visualising software architecture. https://c4model.com",
    "Bruegge, B. y Dutoit, A. (2010). Object-Oriented Software Engineering Using UML, Patterns, and Java, 3.ª ed. Pearson. Cap. 6.",
    "Rosenberg, D. y Stephens, M. (2007). Use Case Driven Object Modeling with UML: Theory and Practice. Apress.",
    "Weitzenfeld, A. (2005). Ingeniería de software orientada a objetos con UML, Java e Internet. Thomson. Cap. 4.",
    "Seidl, M., Scholz, M., Huemer, C. y Kappel, G. (2015). UML @ Classroom. Springer.",
    "IEEE (1998). IEEE Std 830-1998, Recommended Practice for Software Requirements Specifications.",
    "ISO 5807:1985. Information processing — Documentation symbols and conventions for data, program and system flowcharts.",
    "JGraph. draw.io (diagrams.net). https://www.drawio.com",
    "Anthropic. Claude (modelo de lenguaje) y Claude Code. https://www.anthropic.com",
]:
    doc.add_paragraph(ref, style="List Bullet")
page_break()

# ======================================================================
# ANEXO A. PENDIENTES POR RESPONSABLE
# ======================================================================
h1("Anexo A. Pendientes por responsable")
p(
    "Todo lo que quedó marcado en amarillo, ordenado por persona. Las «Reflexiones» son preguntas para que "
    "cada responsable conteste con sus palabras antes de entregar: qué decidió, por qué y qué cambiaría. Los "
    "«Datos por completar» son cosas que solo el equipo sabe (nombres, fechas, acuerdos). El número coincide "
    "con la marca en el texto."
)
for resp in ("Aldo", "Diego", "Israel", "Jenifer"):
    items = [(a, t, x) for r, a, t, x in pend.items if r == resp]
    if not items:
        continue
    h2(f"A.{('Aldo', 'Diego', 'Israel', 'Jenifer').index(resp) + 1} {resp}")
    p(f"{sum(1 for _, t, _ in items if t == 'reflexion')} reflexiones y "
      f"{sum(1 for _, t, _ in items if t == 'dato')} datos por completar.")
    rows = []
    for n, (art, tipo, texto) in enumerate(items, 1):
        rows.append([str(n), art, "Reflexión" if tipo == "reflexion" else "Dato", texto or "(sin detalle)"])
    table(["N.º", "Artefacto", "Tipo", "Qué falta"], rows, widths=[1.1, 4.2, 2.0, 8.7])

# ======================================================================
# ANEXO B. ARCHIVOS DE DRAW.IO
# ======================================================================
h1("Anexo B. Archivos de draw.io")
p(
    "Cada diagrama de este documento tiene su archivo en `entregables/documento-word/drawio/`. Para editarlo: "
    "abre https://app.diagrams.net (o draw.io de escritorio), elige **Archivo → Abrir desde → Dispositivo** y "
    "escoge el archivo. Al terminar, vuelve a capturar la ventana y reemplaza la imagen de `capturas/` con el "
    "mismo nombre."
)
table(
    ["Archivo", "Diagrama", "Sección"],
    [
        ["mindos-contexto-c4.drawio", "Contexto C4", "3.2"],
        ["mindos-casos-de-uso.drawio", "Casos de uso de captura", "3.3"],
        ["mindos-clases.drawio", "Clases del modelo de dominio", "3.5"],
        ["mindos-diccionario.drawio", "Diccionario de datos", "3.6"],
        ["mindos-estados.drawio", "Máquina de estados del objeto cognitivo", "3.8"],
        ["mindos-algoritmo.drawio", "Flujo del turno del asistente", "3.9"],
        ["mindos-navegacion.drawio", "Navegación de la consola", "3.10"],
        ["mindos-storyboard.drawio", "Storyboard capturar y recuperar", "3.11"],
        ["mindos-arquitectura.drawio", "Microservicios", "4.1"],
        ["mindos-objetos.drawio", "Objetos de una decisión", "4.2"],
        ["mindos-secuencia.drawio", "Secuencia del Gateway", "4.4"],
        ["mindos-comunicacion.drawio", "Comunicación de un turno", "4.4"],
        ["mindos-componentes-c4.drawio", "Componentes C4 de Memory", "4.5"],
        ["mindos-componentes.drawio", "Componentes UML", "4.5"],
        ["mindos-despliegue.drawio", "Despliegue", "4.6"],
        ["mindos-actores-1.drawio", "Actores de sistema", "2.3"],
        ["mindos-mapa-de-caracteristicas-1.drawio", "Mapa de características", "2.6"],
        ["mindos-modelo-de-ambiente-1.drawio", "System Landscape", "3.1"],
        ["mindos-estilo-arquitectonico-1.drawio", "Estilo arquitectónico", "4.1"],
        ["mindos-modelo-de-robustez-1.drawio", "Robustez de CU-01", "4.3"],
        ["mindos-modelo-de-robustez-2.drawio", "Robustez de CU-03", "4.3"],
        ["mindos-modelo-de-robustez-3.drawio", "Robustez de CU-04", "4.3"],
        ["mindos-componentes-1.drawio", "Componentes de Memory, Agents y el borde", "4.5"],
        ["mindos-modelo-de-despliegue-1.drawio", "Nodos de presentación y objetivo", "4.6"],
        ["mindos-clases-de-codigo-1.drawio", "Clases de capturar", "5.1"],
        ["mindos-clases-de-codigo-2.drawio", "Clases del constructor de contexto", "5.1"],
        ["mindos-clases-de-codigo-3.drawio", "Clases del asistente", "5.1"],
    ],
    widths=[5.6, 7.4, 3],
    caption="Archivos de draw.io",
)

doc.save(OUT)
print("ok", OUT, "· figuras:", fig_n, "· tablas con título:", tab_n, "· pendientes:", len(pend.items))
