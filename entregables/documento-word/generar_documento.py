"""Arma el documento Word de entregables de MindOS.

    python entregables/documento-word/generar_documento.py

Junta tres cosas:
- Los artefactos de las carpetas numeradas de `entregables/` (la sección «Contenido» de cada uno),
  pasados a Word con `md_a_word.py`. Sus `[[PENDIENTE]]` quedan resaltados y reunidos en el anexo A.
- Las imágenes distribuidas en las carpetas de cada artefacto: las de la consola salen del Dashboard
  en local con la demo cargada (`scripts/dev_stack.py` + `scripts/demo_escom.py`) y las de diagramas
  son capturas de draw.io con cada archivo editable a su lado.
- El manual de usuario, escrito aquí mismo (sección 6).
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from md_a_word import Pendientes, Render, contenido
from PIL import Image

HERE = Path(__file__).resolve().parent
ENTREGABLES = HERE.parent
OUT = HERE / "Entregables_MindOS_AyDS.docx"

PAGE_W, PAGE_H = Cm(21.59), Cm(27.94)  # carta
MARGIN_LR, MARGIN_TB = Cm(2.5), Cm(2.2)
MAX_W_CM, MAX_H_CM = 16.0, 19.5
LAND_W_CM, LAND_H_CM = 22.9, 14.0


def _indice_imagenes():
    indice = {}
    duplicados = {}
    for path in ENTREGABLES.rglob("*.png"):
        rel = path.relative_to(ENTREGABLES)
        if rel.parts[:2] == ("7-producto-funcionando", "video"):
            continue
        if path.stem in indice:
            duplicados.setdefault(path.stem, [indice[path.stem]]).append(path)
        else:
            indice[path.stem] = path
    if duplicados:
        detalle = "; ".join(
            f"{nombre}.png: {', '.join(str(path.relative_to(ENTREGABLES)) for path in paths)}"
            for nombre, paths in sorted(duplicados.items())
        )
        raise RuntimeError(f"Hay imágenes con nombres duplicados bajo entregables/: {detalle}")
    return indice


IMAGENES = _indice_imagenes()


def _imagen(nombre):
    try:
        return IMAGENES[nombre]
    except KeyError as exc:
        raise FileNotFoundError(f"No se encontró una imagen llamada {nombre}.png bajo entregables/") from exc


_RESPONSABLE = re.compile(r"^\|\s*Responsable\s*\|\s*(.*?)\s*\|\s*$", re.MULTILINE)
_RESP_NORMALIZADO = {"Aldo": "Aldo", "Diego": "Diego", "Israel": "Israel", "Jenifer": "Jennifer",
                     "Jennifer": "Jennifer"}


def _responsable(path):
    match = _RESPONSABLE.search(path.read_text(encoding="utf-8"))
    if not match:
        raise ValueError(f"Falta el campo '| Responsable | X |' en {path.relative_to(ENTREGABLES)}")
    nombre = match.group(1).split("(", 1)[0].strip()
    return _RESP_NORMALIZADO.get(nombre, nombre)

doc = Document()
pend = Pendientes()

# ---------- estilos base ----------
NEGRO = RGBColor(0, 0, 0)


def _fuente(estilo, nombre):
    """Fija la fuente de un estilo y quita las fuentes del tema, que si no ganan sobre la elegida."""
    estilo.font.name = nombre
    rfonts = estilo.element.get_or_add_rPr().get_or_add_rFonts()
    for atributo in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        rfonts.attrib.pop(qn(atributo), None)
    for atributo in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(atributo), nombre)
    estilo.font.color.rgb = NEGRO


st = doc.styles["Normal"]
_fuente(st, "Arial")
st.font.size = Pt(12)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.0
for name, size in (("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 13), ("Heading 4", 12), ("Heading 5", 12)):
    h = doc.styles[name]
    _fuente(h, "Arial")
    h.font.size = Pt(size)
    h.font.bold = True
    h.font.italic = False

sec = doc.sections[0]
sec.page_height, sec.page_width = PAGE_H, PAGE_W
sec.left_margin = sec.right_margin = MARGIN_LR
sec.top_margin = sec.bottom_margin = MARGIN_TB

fig_n = 0
tab_n = 0

# Versión corta (la que se entrega, ~47 páginas) o completa (todos los artefactos enteros, más de 200).
COMPLETO = "--completo" in sys.argv
if COMPLETO:
    OUT = HERE / "Entregables_MindOS_AyDS_completo.docx"
_SKIP = False


def corto_omite(valor=True):
    """En la versión corta, lo que sigue hasta `corto_omite(False)` no entra al documento."""
    global _SKIP
    _SKIP = valor and not COMPLETO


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


# En la versión corta se quita la 4.2 y la 7.1: se recorre la numeración para que no queden huecos.
_RENUMERA = {"4.3": "4.2", "4.4": "4.3", "4.5": "4.4", "4.6": "4.5", "4.7": "4.6", "7.2": "7.1"}


def _num(text):
    if COMPLETO:
        return text
    head, _, rest = text.partition(" ")
    return f"{_RENUMERA[head]} {rest}" if head in _RENUMERA else text


def h2(text):
    doc.add_heading(_num(text), level=2)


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


def caja(titulo, texto, color="F2F2F2"):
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
    caja("Cuidado.", texto, "F2F2F2")


def table(header, rows, widths=None, caption=None):
    global tab_n
    if caption:
        tab_n += 1
        c = doc.add_paragraph()
        r = c.add_run(f"Tabla {tab_n}. {caption}")
        r.bold = True
        r.font.size = Pt(10)
        c.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, txt in enumerate(header):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(txt)
        run.bold = True
        run.font.size = Pt(10)
        shade(cell, "D9D9D9")
    for row in rows:
        cells = t.add_row().cells
        for i, txt in enumerate(row):
            cells[i].text = ""
            R.inline(cells[i].paragraphs[0], str(txt), size=10)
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
    path = _imagen(name)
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
    """Una captura de draw.io en su propia página horizontal, con su lectura arriba.

    En la versión corta va en la página vertical, junto al texto, para no gastar una hoja por diagrama.
    """
    if not COMPLETO:
        if intro:
            p(intro)
        img(name, caption + " Captura de draw.io.", max_h=11.5)
        return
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
        if _SKIP or (not COMPLETO and not _con_diagramas):
            return
        w, h = Image.open(_imagen(name)).size
        if h / w > 0.9:
            img(name, cap + " Captura de draw.io.", max_h=17 if COMPLETO else 12)
        else:
            diagrama(name, cap)
    return poner


_con_diagramas = True
_HEADING = re.compile(r"^(#{2,6})\s+(.*)$")
_PEND_MD = re.compile(r"\s*\[\[PENDIENTE(?::.*?)?\]\]", re.S)


def recortar(md, partes=None, preambulo=True, max_filas=None):
    """Deja del Markdown solo las secciones cuyo título empieza con alguno de `partes`.

    Una sección incluye sus subtítulos. Las tablas se cortan a `max_filas` filas de datos.
    """
    if partes is not None:
        salida, dentro, nivel = [], preambulo, 0
        for line in md.splitlines():
            m = _HEADING.match(line.strip())
            if m:
                n = len(m.group(1))
                titulo = m.group(2).strip("` ")
                if dentro and nivel and n > nivel:
                    pass  # subtítulo de una sección elegida
                else:
                    dentro = any(titulo.startswith(x) for x in partes)
                    nivel = n if dentro else 0
            if dentro:
                salida.append(line)
        md = "\n".join(salida)
    if max_filas is not None:
        salida, filas = [], 0
        for line in md.splitlines():
            if line.strip().startswith("|"):
                if not re.match(r"^\|[\s\-|:]+\|$", line.strip()):
                    filas += 1
                if filas > max_filas + 1:  # +1: el encabezado
                    continue
            else:
                filas = 0
            salida.append(line)
        md = "\n".join(salida)
    return md


def artefacto(ruta, titulo, nombre_anterior, nivel=2, intro=None, partes=None, preambulo=True, max_filas=None,
              diagramas=True):
    """Un artefacto con la persona a cargo. En la versión corta, solo `partes`."""
    global _con_diagramas
    path = ENTREGABLES / ruta
    resp = _responsable(path)
    R.diagrama = _diagrama_de(nombre_anterior)
    _con_diagramas = diagramas
    doc.add_heading(_num(titulo), level=nivel)
    meta = doc.add_paragraph()
    texto = f"Responsable: {resp}" if not COMPLETO else f"Responsable: {resp}  ·  Archivo: entregables/{ruta}"
    r = meta.add_run(texto)
    r.font.size = Pt(10)
    r.italic = True
    if intro:
        p(intro)
    md = contenido(path)
    if not COMPLETO:
        # Lo que falta escribir se queda en el borrador y en la versión completa; aquí no estorba.
        md = recortar(_PEND_MD.sub("", md), partes, preambulo, max_filas)
    R.render(md, resp, titulo, base_level=nivel + 1, shade=shade)
    _con_diagramas = True


def _saltable(f):
    def envuelta(*args, **kwargs):
        if _SKIP:
            return None
        return f(*args, **kwargs)
    return envuelta


for _nombre in ("h1", "h2", "h3", "h4", "p", "bullets", "pasos", "caja", "nota", "ojo", "table", "img",
                "diagrama", "page_break", "artefacto", "_orient"):
    globals()[_nombre] = _saltable(globals()[_nombre])


# ---------- pie de página con número ----------
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
fp.add_run("MindOS · Análisis y Diseño de Sistemas · pág. ").font.size = Pt(9)
field(fp, "PAGE")

# ======================================================================
# PORTADA
# ======================================================================
# Portada como la de cualquier trabajo de la ESCOM: logos, escuela, materia, proyecto, equipo y profesora.
LOGOS = HERE / "logos"


def _sin_bordes(tabla):
    tbl_pr = tabla._tbl.tblPr
    bordes = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{lado}")
        b.set(qn("w:val"), "nil")
        bordes.append(b)
    tbl_pr.append(bordes)


def _centrado(texto, size, bold=False, color=None, italic=False, antes=0, despues=4):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_before = Pt(antes)
    par.paragraph_format.space_after = Pt(despues)
    r = par.add_run(texto)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color:
        r.font.color.rgb = color
    return par


enc = doc.add_table(rows=1, cols=3)
_sin_bordes(enc)
enc.alignment = WD_TABLE_ALIGNMENT.CENTER
enc.autofit = False
for cell, w in zip(enc.rows[0].cells, (3.2, 10.0, 3.2), strict=False):
    cell.width = Cm(w)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
enc.rows[0].cells[0].paragraphs[0].add_run().add_picture(str(LOGOS / "IPN.png"), height=Cm(3.2))
enc.rows[0].cells[2].paragraphs[0].add_run().add_picture(str(LOGOS / "ESCOM.png"), width=Cm(3.2))
for i in (0, 2):
    enc.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
centro = enc.rows[0].cells[1].paragraphs[0]
centro.alignment = WD_ALIGN_PARAGRAPH.CENTER
for texto, tam in (("INSTITUTO POLITÉCNICO NACIONAL", 14), ("\nESCUELA SUPERIOR DE CÓMPUTO", 13)):
    r = centro.add_run(texto)
    r.bold = True
    r.font.size = Pt(tam)
    r.font.name = "Arial"

_centrado("ANÁLISIS Y DISEÑO DE SISTEMAS", 14, bold=True, antes=60, despues=40)
_centrado("PROYECTO FINAL", 13, bold=True, despues=6)
_centrado("MindOS", 20, bold=True, despues=6)
_centrado("Documento de artefactos, entregables y manual de usuario", 12, despues=60)

_centrado("INTEGRANTES:", 12, bold=True, despues=6)
for nombre in ("Arguello Ruelas Israel", "Canales Zendreros Diego Damian", "Rueda Manzano Jennifer",
               "Zamora Gonzalez Aldo Hermilo"):
    _centrado(nombre, 12, despues=2)

_centrado("PROFESORA:", 12, bold=True, antes=36, despues=6)
_centrado("Reyna Elia Melara Abarca", 12, despues=2)
_centrado("GRUPO:", 12, bold=True, antes=24, despues=6)
_centrado("4BV1", 12, despues=2)

_centrado("Ciudad de México, diciembre de 2026", 12, antes=70)
page_break()

# ======================================================================
# CARÁTULA DE VERSIONES + ÍNDICE
# ======================================================================
h1("Carátula de versiones")
p(
    "Cada integrante tiene a su cargo una parte del documento. La tabla de abajo dice qué le toca a cada "
    "quien; la de versiones, qué se agregó en cada etapa del proyecto."
)
table(
    ["Integrante", "Rol", "Partes del documento a su cargo"],
    [
        ["Aldo Hermilo Zamora Gonzalez", "Requerimientos", "Visión, stakeholders, actores, SRS, reglas de negocio, mapa de "
         "características, backlog, diccionario de datos y especificación de los casos de uso."],
        ["Diego Damian Canales Zendreros", "Programación", "Modelo CRC, modelo de robustez, código, pruebas, estado de los "
         "requerimientos y el sistema funcionando."],
        ["Israel Arguello Ruelas", "Servidores e infraestructura", "Modelo de ambiente, estilo arquitectónico, componentes, "
         "despliegue e instalación del sistema."],
        ["Jennifer Rueda Manzano", "UX/UI", "Flujo de navegación, storyboard, diseño de la interfaz, capturas del producto y "
         "manual de usuario."],
    ],
    widths=[4.4, 3.2, 8.4],
    caption="Quién está a cargo de cada parte",
)
table(
    ["Versión", "Fecha", "Hora", "Autor", "Cambio"],
    [
        # Fecha y hora las llena el equipo en el Word.
        ["0.1", "", "", "Equipo", "Idea del proyecto, alcance y reparto de las partes."],
        ["0.2", "", "", "Equipo", "Requerimientos: visión, stakeholders, actores, SRS y reglas de negocio."],
        ["0.3", "", "", "Equipo", "Modelo de análisis: casos de uso, CRC, dominio, comportamiento y navegación."],
        ["0.4", "", "", "Equipo", "Modelo de diseño: arquitectura, robustez, componentes, despliegue e interfaz."],
        ["0.5", "", "", "Equipo", "Implementación, pruebas y capturas del sistema funcionando."],
        ["0.6", "", "", "Equipo", "Manual de usuario y diagramas en draw.io."],
        ["0.7", "", "", "Equipo", "Integración del documento: portada, índice, tarjetas CRC y formato."],
        ["1.0", "", "", "Equipo", "Versión que se entrega."],
    ],
    widths=[1.5, 2.3, 2.1, 1.9, 8.2],
    caption="Versiones del documento",
)

page_break()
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
        ["2. Requerimientos", "Visión, stakeholders, actores, SRS, reglas de negocio, mapa de características, backlog y estado de cada requerimiento.", "Aldo"],
        ["3. Modelo de análisis", "Ambiente y contexto, casos de uso, CRC, dominio, diccionario de datos, especificación de "
                                  "los cinco casos de uso, comportamiento, algoritmos, navegación y storyboard.", "Aldo, Diego, Israel y Jennifer"],
        ["4. Modelo de diseño", "Estilo arquitectónico, objetos, robustez, interacción, componentes, despliegue y diseño de la GUI.",
         "Israel, Diego y Jennifer"],
        ["5. Implementación y pruebas", "Las clases de código que explicamos y las pruebas, con la corrida del 03/12/2026.", "Diego"],
        ["6. Manual de usuario", "Cómo se usa MindOS, paso a paso y con capturas, en cuatro partes.", "Los cuatro, una parte cada uno"],
        ["7. El producto funcionando", "Las capturas que van en las diapositivas del video.", "Jennifer"],
        ["8 y 9", "Uso de IA y referencias.", "Equipo"],
    ] + ([
        ["Anexo A", "Lo que le falta escribir a cada quien y los datos que faltan.", "Cada integrante"],
        ["Anexo B", "Los archivos de draw.io de cada diagrama.", "Equipo"],
    ] if COMPLETO else []),
    widths=[3.6, 9.4, 3.0],
    caption="Mapa del documento",
)
p("Convenciones de lectura:")
bullets([
    ("Negritas: ", "un botón, una opción del menú o un campo de la consola, tal como aparece en pantalla."),
    ("Comillas latinas «…»: ", "un texto que la consola muestra, copiado tal cual."),
] + ([
    ("Marcas en amarillo: ", "algo que todavía falta escribir. «Le toca a …» es una parte que esa persona "
                            "escribe con sus palabras (anexo A); «Falta» es un dato que no tenemos todavía."),
    ("Diagramas: ", "se ven en páginas horizontales para que se lean. Cada uno es una captura de draw.io con el "
                    "diagrama abierto; el archivo editable está en el anexo B."),
] if COMPLETO else [
    ("Diagramas: ", "cada uno es una captura de draw.io con el diagrama abierto. Esta es la versión corta del "
                    "documento: cada artefacto completo está en su carpeta numerada bajo entregables/."),
]))
page_break()

# ======================================================================
# 2. REQUERIMIENTOS
# ======================================================================
h1("2. Requerimientos")
p(
    "Los artefactos de requerimientos están a cargo de Aldo. Aquí va lo principal de cada uno, en el formato que "
    "eligió el equipo: visión según Wiegers (con la actividad «Design the Product Box» antes), SRS en IEEE "
    "830 reducido, requerimientos no funcionales con la taxonomía de Sommerville y reglas de negocio con el "
    "formato detallado de Scott Ambler."
)
artefacto("2-requerimientos/2.1-vision-del-producto/README.md", "2.1 Visión del producto", "vision-del-producto",
          partes=["Enunciado de visión", "Design the Product Box"], preambulo=False)
artefacto("2-requerimientos/2.2-stakeholders/README.md", "2.2 Definición de stakeholders", "stakeholders", partes=["Registro"], preambulo=False,
          max_filas=6)
artefacto("2-requerimientos/2.3-actores/README.md", "2.3 Definición de actores", "actores", partes=["Tabla de actores"],
          preambulo=False, diagramas=False)
artefacto("2-requerimientos/2.4-srs/README.md", "2.4 Especificación de requerimientos de software (SRS)", "srs",
          partes=["1. Propósito", "2. Alcance", "4.4 Restricciones"])
if not COMPLETO:
    p("Los 30 requerimientos funcionales y los 22 no funcionales, cada uno con su avance, están en la tabla de "
      "la sección 2.8.")
artefacto("2-requerimientos/2.5-reglas-de-negocio/README.md", "2.5 Reglas de negocio", "reglas-de-negocio", partes=["RN-01", "RN-07"])
if not COMPLETO:
    _rn = re.findall(r"^### (RN-\d+) (.+)$", contenido(ENTREGABLES / "2-requerimientos/2.5-reglas-de-negocio/README.md"), re.M)
    table(["Id", "Regla"], [[i, t] for i, t in _rn], widths=[1.8, 14.2], caption="Las 18 reglas de negocio")
artefacto("2-requerimientos/2.6-mapa-de-caracteristicas/README.md", "2.6 Características de alto nivel: mapa de características", "mapa-de-caracteristicas",
          partes=[])
artefacto("2-requerimientos/2.7-backlog-y-tablero/README.md", "2.7 Gestión del proyecto: backlog y tablero", "backlog-y-tablero",
          partes=["Tablero de requerimientos"])

# --- 2.8 Estado de los requerimientos ---------------------------------------------------------
# (id, requerimiento en corto, avance %, qué hay y qué falta)
ESTADO_RF = [
    ("RF-01", "Iniciar sesión con usuario y contraseña (JWT de 24 h)", 100, "Hecho, con pruebas y en uso en la consola."),
    ("RF-02", "Toda ruta de servicio exige clave de API o JWT", 100, "Hecho, con pruebas."),
    ("RF-03", "Aprobar y activar rutinas solo lo puede hacer una persona", 100, "Hecho, con pruebas (403 con la clave de servicio)."),
    ("RF-04", "Capturar crea un objeto o una versión nueva", 100, "Hecho, con pruebas y probado en vivo contra PostgreSQL."),
    ("RF-05", "Guardar el origen de cada captura", 100, "Hecho, con pruebas; se ve en la búsqueda."),
    ("RF-06", "Detectar casi duplicados (92 %)", 90, "Hecho y probado con embeddings simulados. Falta probarlo con embeddings reales de Ollama."),
    ("RF-07", "Archivar sin borrar y poder restaurar", 100, "Hecho, con pruebas."),
    ("RF-08", "Cerrar una relación sin borrarla", 100, "Hecho, con pruebas."),
    ("RF-09", "Detectar contradicciones confirmadas por el modelo", 85, "Hecho y probado con un modelo simulado. Falta la prueba con Ollama real."),
    ("RF-10", "Búsqueda por significado sin lo archivado", 85, "Hecho. En la laptop busca por palabras (embeddings léxicos); por significado necesita Ollama."),
    ("RF-11", "Contexto del agente con pesos de similitud, importancia, recencia y confianza", 100, "Hecho, con pruebas."),
    ("RF-12", "Las siete preguntas de la API cognitiva", 100, "Hecho, con pruebas y en la consola."),
    ("RF-13", "Patrones por tipo y por mes", 100, "Hecho, con pruebas."),
    ("RF-14", "Registrar una decisión con su evidencia", 100, "Hecho, con pruebas."),
    ("RF-15", "Ver la memoria como estaba en una fecha", 100, "Hecho, con pruebas y en la línea de tiempo."),
    ("RF-16", "Una acción delicada espera aprobación", 100, "Hecho, con pruebas y en la vista de aprobaciones."),
    ("RF-17", "Replanificar si el revisor rechaza un paso (máximo 3)", 100, "Hecho, con pruebas."),
    ("RF-18", "Asistente en streaming con herramientas de memoria", 100, "Hecho y probado con la API real de Claude."),
    ("RF-19", "Guardar en memoria solo cuando la persona lo pide", 100, "Hecho y probado en vivo."),
    ("RF-20", "Búsqueda y lectura web del asistente", 100, "Hecho y probado en vivo (prueba de aceptación de la sección 5.2)."),
    ("RF-21", "Asistente de demostración sin clave de Claude", 100, "Hecho, con pruebas."),
    ("RF-22", "Una rutina propuesta por el asistente nace sin activar", 100, "Hecho, con pruebas y en vivo."),
    ("RF-23", "El planificador ejecuta las rutinas activas que ya tocan", 100, "Hecho, con pruebas; una rutina real corrió en vivo (sección 5.2)."),
    ("RF-24", "Capturar desde WhatsApp", 70, "Traductor y API probados (14 pruebas). Falta probarlo con un teléfono real: hay que escanear el QR."),
    ("RF-25", "Conversar con el asistente desde Telegram", 100, "Hecho, con pruebas y probado con el bot real @MindOS_escom_bot."),
    ("RF-26", "Sacar texto de imágenes, PDF y audio", 60, "Código y pruebas escritos. En la laptop corre simulado: falta instalar Tesseract y la prueba de audio no pasa en Windows."),
    ("RF-27", "Servidor MCP con sus cinco herramientas", 100, "Hecho, con pruebas; la clave se probó con el servidor real."),
    ("RF-28", "Consola web con todas las vistas", 100, "Hecho y revisado en el navegador."),
    ("RF-29", "Identificador de correlación en cada petición", 100, "Hecho, con pruebas."),
    ("RF-30", "Pipeline de captura: deduplica, enlaza y detecta preguntas", 85, "Hecho y probado con un modelo simulado. Falta con Ollama real."),
]
ESTADO_RNF = [
    ("RNF-01", "Máximo 120 peticiones por minuto por IP", 100, "Hecho, con prueba automática."),
    ("RNF-02", "Tiempos máximos hacia los servicios", 90, "Hecho. Falta acordar el tiempo máximo aceptable de un turno del asistente."),
    ("RNF-03", "Ninguna petición pasa de 10 MiB", 100, "Hecho, con prueba automática."),
    ("RNF-04", "Embeddings de 768 dimensiones", 100, "Hecho; la columna de la base tiene ese tamaño."),
    ("RNF-05", "Límites de memoria de los contenedores", 50, "Escritos en el compose, pero no se ha levantado con Docker: no hay servidor."),
    ("RNF-06", "Si falla el limitador, la petición pasa", 100, "Hecho, con prueba automática."),
    ("RNF-07", "Si falla el modelo, no se inventa una contradicción", 100, "Hecho, con prueba automática."),
    ("RNF-08", "Una rutina que falla se anota y se agenda la siguiente", 100, "Hecho, con prueba automática."),
    ("RNF-09", "Se guarda en la base antes de avisar al bus", 90, "Hecho. Falta la prueba de que se cae Redis justo después de guardar."),
    ("RNF-10", "Contraseña solo como hash Argon2id", 100, "Hecho, con pruebas."),
    ("RNF-11", "CORS solo para la consola", 100, "Hecho, con pruebas."),
    ("RNF-12", "El MCP por HTTP exige su propia clave", 100, "Hecho, con pruebas y con el servidor real."),
    ("RNF-13", "El asistente responde en el idioma del mensaje y cita sus fuentes", 80, "Hecho. Falta la prueba con alguien de fuera del equipo."),
    ("RNF-14", "Consola usable con un solo sistema visual", 80, "Hecho. Falta el criterio de la GUI en los casos de uso (Jennifer)."),
    ("RNF-15", "Portabilidad (Python 3.12+, PostgreSQL con pgvector, Next.js)", 80, "Corre en la laptop con Windows y PostgreSQL 18. Falta levantarlo con el compose."),
    ("RNF-16", "El dominio no depende de la infraestructura", 90, "Se cumple; se revisa en cada pull request, no hay comprobación automática."),
    ("RNF-17", "Sistema de una sola persona", 100, "Se cumple. El bot de Telegram lo comparte el equipo con una sola memoria."),
    ("RNF-18", "CI con ruff, pytest e imágenes", 100, "El CI de GitHub Actions está en verde en master."),
    ("RNF-19", "Dependencia de la API de Claude", 90, "Documentada. Falta que el equipo acepte el costo de privacidad."),
    ("RNF-20", "Dependencia de Ollama, con modo léxico para desarrollo", 100, "Hecho; en la laptop se usa el modo léxico."),
    ("RNF-21", "WhatsApp entra por Baileys, librería no oficial", 90, "Documentada. Falta decidir qué hacer si el enlace deja de funcionar."),
    ("RNF-22", "Telegram no registra el token y solo atiende a los autorizados", 100, "Hecho, con pruebas y con el bot real."),
]


def _promedio(filas):
    return round(sum(f[2] for f in filas) / len(filas))


h2("2.8 Estado de los requerimientos")
p(
    "Esta tabla dice qué tenemos de cada requerimiento del SRS (sección 2.4) y en qué porcentaje. Lo "
    "medimos así:"
)
bullets([
    "**100 %**: está hecho, tiene pruebas automáticas que corren en el CI y lo usamos en la demo.",
    "**80-90 %**: está hecho y probado, pero falta probarlo en el entorno real (Ollama, Docker o un "
    "servidor) o falta una decisión del equipo.",
    "**50-70 %**: el código está, pero una parte no se ha podido probar en la laptop de la demo.",
])
p(
    f"En promedio llevamos **{_promedio(ESTADO_RF)} %** de los {len(ESTADO_RF)} requerimientos funcionales "
    f"y **{_promedio(ESTADO_RNF)} %** de los {len(ESTADO_RNF)} no funcionales. Ninguno se quedó sin empezar. "
    "Lo que falta casi todo es probar con servicios que no corren en la laptop (Ollama, Docker, un "
    "teléfono con WhatsApp) y algunas decisiones que están en el anexo A."
)
table(
    ["Id", "Requerimiento", "Avance", "Qué hay y qué falta"],
    [[i, r, f"{a} %", n] for i, r, a, n in ESTADO_RF],
    widths=[1.6, 5.4, 1.6, 7.4],
    caption="Avance de los requerimientos funcionales",
)
table(
    ["Id", "Requerimiento", "Avance", "Qué hay y qué falta"],
    [[i, r, f"{a} %", n] for i, r, a, n in ESTADO_RNF],
    widths=[1.7, 5.3, 1.6, 7.4],
    caption="Avance de los requerimientos no funcionales",
)
page_break()

# ======================================================================
# 3. ANÁLISIS
# ======================================================================
h1("3. Modelo de análisis")
p(
    "Los diagramas están hechos en draw.io (diagrams.net), que los deja como figuras editables. Las "
    "imágenes son capturas de draw.io con el diagrama abierto; los archivos están en el anexo B. Las "
    "mismas capturas se ven en la sección Diagramas de la consola."
)

artefacto("3-analisis/3.1-modelo-de-ambiente/README.md", "3.1 Modelo de ambiente", "modelo-de-ambiente",
          partes=["1. La persona", "3. System Landscape"], preambulo=False)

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

# Tarjetas CRC en el formato clásico: nombre de la clase arriba, responsabilidades a la izquierda y
# colaboradores a la derecha. El artefacto largo, con el código de cada una, sigue en su carpeta numerada.
TARJETAS_CRC = [
    ("ObjetoCognitivo",
     ["Saber qué es: nota, tarea, decisión, hecho…", "Saber cuál es su versión actual",
      "Archivarse sin borrarse", "Restaurarse si se archivó por error"],
     ["VersionDelObjeto", "Relacion", "Fuente"]),
    ("VersionDelObjeto",
     ["Guardar el texto de cada cambio", "Recordar cuál era la versión anterior",
      "Decir desde cuándo y hasta cuándo valió", "Guardar qué tan segura es la información"],
     ["ObjetoCognitivo", "Fuente", "Evidencia"]),
    ("Relacion",
     ["Unir dos objetos", "Decir qué tipo de unión es (apoya, contradice, viene de…)",
      "Guardar hasta cuándo fue válida"],
     ["ObjetoCognitivo"]),
    ("ServicioDeCaptura",
     ["Recibir lo que llega por WhatsApp, Telegram, la consola o la CLI",
      "Sacar el texto de fotos, PDF y audios", "Mandar la nota a la memoria",
      "Proponer enlaces con notas parecidas", "Avisar al asistente si la nota era una pregunta"],
     ["Memoria", "LectorDeArchivos", "AsistentePersonal"]),
    ("Memoria",
     ["Guardar cada nota con su versión y su fuente", "Revisar si la nota ya estaba guardada",
      "Buscar notas por significado", "Avisar cuando se crea o cambia una nota"],
     ["ObjetoCognitivo", "VersionDelObjeto", "DetectorDeContradicciones"]),
    ("DetectorDeContradicciones",
     ["Comparar un hecho nuevo con los que se parecen", "Preguntarle al modelo si los dos pueden ser ciertos",
      "Marcar la contradicción con su explicación"],
     ["Memoria", "Relacion"]),
    ("ArmadorDeContexto",
     ["Juntar las notas que sirven para una pregunta", "Ordenarlas por parecido, importancia y fecha",
      "Darle a cada nota una cita (n1, n2…)"],
     ["Memoria", "Relacion", "AsistentePersonal"]),
    ("AsistentePersonal",
     ["Contestar lo que pregunta el usuario", "Citar las notas de donde saca la respuesta",
      "Usar herramientas: buscar, guardar, proponer rutinas", "Deshacer el turno si algo falla"],
     ["ArmadorDeContexto", "Conversacion", "Aprobacion"]),
    ("Aprobacion",
     ["Pausar una acción delicada hasta que el dueño la revise", "Ejecutarla si el dueño la aprueba",
      "Guardar quién la resolvió y cuándo"],
     ["AsistentePersonal", "EpisodioDeRazonamiento"]),
]


def tarjeta_crc(nombre, responsabilidades, colaboradores):
    t = doc.add_table(rows=3, cols=2)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    arriba = t.cell(0, 0).merge(t.cell(0, 1))
    arriba.text = ""
    rr = arriba.paragraphs[0].add_run(nombre)
    rr.bold = True
    rr.font.size = Pt(12)
    arriba.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for celda, texto in zip(t.rows[1].cells, ("Responsabilidades", "Colaboradores"), strict=False):
        celda.text = ""
        rr = celda.paragraphs[0].add_run(texto)
        rr.bold = True
        rr.font.size = Pt(10)
    for celda, lista in zip(t.rows[2].cells, (responsabilidades, colaboradores), strict=False):
        celda.text = ""
        for k, item in enumerate(lista):
            par = celda.paragraphs[0] if k == 0 else celda.add_paragraph()
            par.paragraph_format.space_after = Pt(1)
            par.add_run(("• " if lista is responsabilidades else "") + item).font.size = Pt(10)
    for fila in t.rows:
        for celda, w in zip(fila.cells, (10.5, 5.5), strict=False):
            celda.width = Cm(w)
    for fila in t.rows:
        tr_pr = fila._tr.get_or_add_trPr()
        no_partir = OxmlElement("w:cantSplit")
        tr_pr.append(no_partir)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


h2("3.4 Modelo CRC")
meta_crc = doc.add_paragraph()
r_crc = meta_crc.add_run("Responsable: Diego")
r_crc.italic = True
r_crc.font.size = Pt(10)
p(
    "Usamos tarjetas CRC (Clase, Responsabilidades, Colaboradores) como las propone Scott Ambler: cada tarjeta "
    "es una clase, a la izquierda va lo que le toca hacer y a la derecha las clases que le ayudan. Primero las "
    "hicimos en papel para repartir el trabajo y luego las pasamos aquí. Las tres primeras son las cosas que "
    "se guardan; las demás son las que hacen el trabajo."
)
for _nombre_crc, _resp_crc, _colab_crc in TARJETAS_CRC:
    if not _SKIP:
        tarjeta_crc(_nombre_crc, _resp_crc, _colab_crc)

h2("3.5 Modelo de dominio")
p(
    "El modelo de dominio tiene dos partes. El Knowledge Graph guarda lo que se sabe: objetos, versiones, "
    "relaciones y fuentes. El Thinking Graph guarda cómo se llegó a algo: episodios de razonamiento y sus "
    "pasos. La clase que más nos costó definir fue VersionDelObjeto, porque de ella depende que nada se borre."
)
diagrama("d-clases", "Diagrama de clases del modelo de dominio.",
         "Cómo se lee: ObjetoCognitivo es la nota que no cambia de identidad; cada cambio crea una "
         "VersionDelObjeto. Fuente guarda de dónde vino cada versión y Relacion une dos objetos con un tipo "
         "(apoya, contradice…). A la derecha, EpisodioDeRazonamiento y sus pasos guardan cómo pensó el agente.")

artefacto("3-analisis/3.6-diccionario-de-datos/README.md", "3.6 Diccionario de datos", "diccionario-de-datos",
          partes=["3. Memory"], preambulo=False)
corto_omite()
diagrama("d-diccionario", "Diagrama del diccionario de datos.")
corto_omite(False)

h2("3.7 Especificación de requerimientos de los casos de uso")
p(
    "El curso marca esta parte como muy importante. Especificamos cinco casos de uso. Cada uno trae su "
    "texto de caso de uso, las historias de usuario que lo parten, sus pruebas de aceptación, el diseño de "
    "la pantalla y los datos que usa. Las pantallas están en el manual (sección 6)."
)
if not COMPLETO:
    p("En esta versión va completo el texto de especificación de CU-01, el caso que más usa el sistema. Los otros "
      "cuatro (CU-02 Buscar, CU-03 Preguntar al asistente, CU-04 Resolver una aprobación y CU-05 Programar una "
      "rutina) siguen el mismo formato y están completos en el repositorio.")
artefacto("3-analisis/3.7-especificacion-de-casos-de-uso/cu-01-capturar.md", "CU-01 Capturar conocimiento", "especificacion-cu-01-capturar", nivel=3,
          partes=["Flujo básico", "Flujos de excepción"], preambulo=False)
corto_omite()
artefacto("3-analisis/3.7-especificacion-de-casos-de-uso/cu-02-buscar.md", "CU-02 Buscar", "especificacion-cu-02-buscar", nivel=3)
artefacto("3-analisis/3.7-especificacion-de-casos-de-uso/cu-03-preguntar-asistente.md", "CU-03 Preguntar al asistente", "especificacion-cu-03-preguntar-asistente", nivel=3)
artefacto("3-analisis/3.7-especificacion-de-casos-de-uso/cu-04-resolver-aprobacion.md", "CU-04 Resolver una aprobación", "especificacion-cu-04-resolver-aprobacion", nivel=3)
artefacto("3-analisis/3.7-especificacion-de-casos-de-uso/cu-05-programar-rutina.md", "CU-05 Programar una rutina", "especificacion-cu-05-programar-rutina", nivel=3)
corto_omite(False)

h2("3.8 Modelo de comportamiento")
p(
    "Para el comportamiento hicimos diagramas de actividades de los escenarios de los casos de uso y una "
    "máquina de estados del ciclo de vida de un objeto. Un objeto empieza vigente y puede pasar a "
    "reemplazado por una versión nueva o a archivado, pero ningún estado lo elimina."
)
diagrama("d-estados", "Máquina de estados del ciclo de vida de un objeto cognitivo.",
         "Cómo se lee: el estado «Vigente» agrupa los estados de cada versión (activo, borrador, hipótesis, "
         "hecho…). Cuando llega una versión nueva la nota sigue vigente. «Archivado» la esconde de las "
         "búsquedas, pero se puede restaurar. No hay un estado de borrado.")

h2("3.9 Algoritmos")
p(
    "Elegimos diagrama de flujo (ISO 5807) para el turno del asistente, que es el algoritmo más difícil del "
    "sistema: el modelo puede pedir herramientas varias veces antes de responder, y hay que cortar si se "
    "pasa de las rondas permitidas, si la respuesta se corta o si la API falla. Los círculos «A» y «E» son "
    "conectores: «A» regresa a pedir otra respuesta y «E» lleva a revertir el turno."
)
if COMPLETO:
    _orient(False)
img("d-algoritmo", "Diagrama de flujo del turno del asistente. Captura de draw.io.", max_h=21 if COMPLETO else 15)

artefacto("3-analisis/3.10-flujo-de-navegacion/README.md", "3.10 Flujo de navegación", "flujo-de-navegacion", partes=["2. Máquina de estados"],
          preambulo=False)
artefacto("3-analisis/3.11-storyboard/README.md", "3.11 Storyboard", "storyboard", partes=[])
diagrama("d-storyboard", "Storyboard: capturar y recuperar.")
page_break()

# ======================================================================
# 4. DISEÑO
# ======================================================================
h1("4. Modelo de diseño")
artefacto("4-diseno/4.1-estilo-arquitectonico/README.md", "4.1 Estilo arquitectónico", "estilo-arquitectonico",
          partes=["1. El estilo que tiene", "2. El estilo de Bruegge"], preambulo=False)
diagrama("d-arquitectura", "Diagrama de microservicios (estilo arquitectónico).",
         "Cómo se lee: Traefik es la única entrada (puertos 80 y 443) y pasa todo al Gateway, que autentica y "
         "reparte a Memory, Agents, Comms y el servidor MCP. PostgreSQL y Redis solo los ven los servicios.")

corto_omite()
h2("4.2 Modelo de objetos")
p(
    "El diagrama de objetos muestra un caso concreto: una decisión con dos versiones, su fuente y la "
    "evidencia que la respalda. Nos sirvió para revisar que el modelo de clases sí aguantaba el caso real."
)
diagrama("d-objetos", "Diagrama de objetos de una decisión con versiones.")
corto_omite(False)

artefacto("4-diseno/4.3-modelo-de-robustez/README.md", "4.3 Modelo de robustez", "modelo-de-robustez", partes=["CU-01 Capturar"],
          preambulo=False)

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

artefacto("4-diseno/4.5-componentes/README.md", "4.5 Componentes de software", "componentes",
          partes=["1. Componentes por servicio"], preambulo=False)
corto_omite()
diagrama("d-componentes-c4", "Diagrama de componentes C4 del servicio Memory.")
corto_omite(False)
diagrama("d-componentes", "Diagrama de componentes UML del sistema.")

artefacto("4-diseno/4.6-modelo-de-despliegue/README.md", "4.6 Modelo de despliegue", "modelo-de-despliegue",
          partes=["1. Despliegue de las presentaciones"], preambulo=False)
diagrama("d-despliegue", "Diagrama de despliegue.")

artefacto("4-diseno/4.7-diseno-de-gui/README.md", "4.7 Diseño de la interfaz (GUI)", "diseno-de-gui",
          partes=["/assistant"], preambulo=False)
page_break()

# ======================================================================
# 5. IMPLEMENTACIÓN Y PRUEBAS
# ======================================================================
h1("5. Implementación y pruebas")
artefacto("5-implementacion-y-pruebas/5.1-codigo/README.md", "5.1 Código", "clases-de-codigo", partes=["1. Deduplicación"])
artefacto("5-implementacion-y-pruebas/5.2-pruebas/README.md", "5.2 Pruebas", "pruebas", partes=["Cuántas hay"])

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
    ],
    widths=[3.8, 6.4, 5.8],
    caption="Resultado de las pruebas automáticas",
)
if COMPLETO:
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
    "integrante según su rol:"
)
table(
    ["Parte", "Tema", "Responsable"],
    [
        ["A", "Primeros pasos: entrar, la portada, el menú, la guía interactiva y capturar.", "Jennifer"],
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
p("Responsable: Jennifer.", italic=True)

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

corto_omite()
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
if COMPLETO:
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
        ["Diagramas", "—", "Los diagramas de este documento, por fase."],
    ],
    widths=[2.8, 6.2, 7],
    caption="Menú de la consola",
)
p(
    "A la derecha están **Capturar** y **Preguntar**, que llevan directo a esas pantallas, y un círculo con "
    "las iniciales del usuario: ahí está **Cerrar sesión**. En el celular el menú se abre con el botón de "
    "la esquina y se cierra con **Cerrar menú** o con la tecla Escape."
)
img("16-diagramas", "Diagramas: los de este documento, con sus filtros por fase.", max_h=10)
p(
    "La página **Producción** (http://localhost:3000/produccion, también pública en Vercel) explica cómo "
    "quedaría MindOS en un servidor: las etapas y cuáles están en curso o pendientes. El botón **Entrar** lleva a la pantalla de inicio de sesión."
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

corto_omite(False)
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
p("Responsable: Diego.", italic=True)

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
corto_omite()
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

corto_omite(False)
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
corto_omite()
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

corto_omite(False)

# ---------------- PARTE C ----------------
h2("Parte C. Casos de punta a punta")
p("Responsable: Aldo.", italic=True)
p(
    "Esta parte junta las pantallas de las partes A y B en tareas completas, como las haría un estudiante "
    "a fin de semestre. Cada caso dice qué quieres lograr, los pasos y cómo sabes que salió bien."
)

corto_omite()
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

corto_omite(False)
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

corto_omite()
h3("C.6 Aprobar o rechazar una acción del agente")
pasos([
    "Cuando el agente quiere hacer algo delicado, se detiene y deja la acción en **Agentes → Aprobaciones**.",
    "Cada acción dice qué quiere hacer el agente y por qué.",
    "Pulsa **Aprobar** para que siga o **Rechazar** para cancelarla. **Actualizar** vuelve a consultar la bandeja.",
    "Si no hay nada pendiente, la pantalla dice «No hay nada esperando tu aprobación.».",
])
img("13-aprobaciones", "Aprobaciones sin acciones pendientes.", max_h=8)

corto_omite(False)

# ---------------- PARTE D ----------------
h2("Parte D. Instalación, operación y solución de problemas")
p("Responsable: Israel.", italic=True)

corto_omite()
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

corto_omite(False)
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
nota("Si creaste la base local (`python scripts/local_db.py setup`), la memoria se guarda y sigue ahí al "
     "reiniciar; carga la demostración una sola vez. Si no, todo vive en memoria: al cerrar la terminal 1 se "
     "pierde y hay que volver a correr la terminal 3. No cargues también `dev_stack.py seed`: son notas que no "
     "van con el personaje.")

corto_omite()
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
rc.font.name = "Arial"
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
corto_omite(False)
page_break()

# ======================================================================
# 7. PRODUCTO FUNCIONANDO
# ======================================================================
h1("7. El producto funcionando")
corto_omite()
artefacto("7-producto-funcionando/7.1-capturas-y-diapositivas/README.md", "7.1 Plan de capturas y diapositivas", "capturas-y-diapositivas")
corto_omite(False)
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
if not COMPLETO:
    # Las demás ya salen en el manual (sección 6).
    shots = [s for s in shots if s[0] in ("02-inicio", "08-contradicciones", "12-rutinas")]
for i, (name, title, text) in enumerate(shots, 1):
    h3(f"Captura {i}. {title}")
    p(text)
    img(name, f"{title}.", max_h=10 if COMPLETO else 7.5)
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
                                       "primeros borradores de los artefactos a partir del código (los de las "
                                       "carpetas numeradas de `entregables/`, que así lo dicen en su encabezado); para pasar el "
                                       "código de los diagramas a draw.io y capturarlos; para sacar las capturas de la "
                                       "consola; y para armar este documento, incluido el manual de usuario."),
])
p(
    "Cada integrante revisa su parte contra el sistema funcionando y la reescribe con sus palabras; la "
    "carátula de versiones dice cuándo lo hizo cada quien. Lo que cada uno escribe sobre por qué decidió algo "
    "y qué cambiaría no lo hizo la IA. [Completar: qué cambió cada quien al revisar su parte.]"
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
corto_omite()
page_break()

# ======================================================================
# ANEXO A. PENDIENTES POR RESPONSABLE
# ======================================================================
h1("Anexo A. Pendientes por responsable")
p(
    "Todo lo que quedó marcado en amarillo, ordenado por persona. Las partes «Con tus palabras» son preguntas que "
    "cada quien contesta antes de entregar: qué decidió, por qué y qué cambiaría. Los "
    "«Datos por completar» son cosas que solo el equipo sabe (nombres, fechas, acuerdos). El número coincide "
    "con la marca en el texto."
)
for resp in ("Aldo", "Diego", "Israel", "Jennifer"):
    items = [(a, t, x) for r, a, t, x in pend.items if r == resp]
    if not items:
        continue
    h2(f"A.{('Aldo', 'Diego', 'Israel', 'Jennifer').index(resp) + 1} {resp}")
    p(f"{sum(1 for _, t, _ in items if t == 'reflexion')} preguntas para contestar con sus palabras y "
      f"{sum(1 for _, t, _ in items if t == 'dato')} datos por completar.")
    rows = []
    for n, (art, tipo, texto) in enumerate(items, 1):
        rows.append([str(n), art, "Con tus palabras" if tipo == "reflexion" else "Dato", texto or "(sin detalle)"])
    table(["N.º", "Artefacto", "Tipo", "Qué falta"], rows, widths=[1.1, 4.2, 2.4, 8.3])

# ======================================================================
# ANEXO B. ARCHIVOS DE DRAW.IO
# ======================================================================
h1("Anexo B. Archivos de draw.io")
p(
    "Cada diagrama de este documento tiene su archivo en la subcarpeta `diagramas/` de la carpeta de su "
    "artefacto bajo `entregables/`. Para editarlo: "
    "abre https://app.diagrams.net (o draw.io de escritorio), elige **Archivo → Abrir desde → Dispositivo** y "
    "escoge el archivo. Al terminar, vuelve a capturar la ventana y reemplaza la imagen de esa misma subcarpeta "
    "`diagramas/` con el mismo nombre."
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
corto_omite(False)

# Solo Arial: estilos (incluidos los del tema, como índice y leyendas) y texto con fuente propia.
for _parte in (doc.styles.element, doc.element.body):
    for _rf in list(_parte.iter(qn("w:rFonts"))):
        for _atr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            _rf.attrib.pop(qn(_atr), None)
        for _atr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            _rf.set(qn(_atr), "Arial")
_defaults = doc.styles.element.find(qn("w:docDefaults"))
if _defaults is not None:
    for _rf in _defaults.iter(qn("w:rFonts")):
        for _atr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            _rf.set(qn(_atr), "Arial")
# Todo el texto en negro: quita los colores que dejaron las tablas, los enlaces y las notas.
for _color in list(doc.element.body.iter(qn("w:color"))):
    _color.getparent().remove(_color)
doc.save(OUT)


def actualizar_indice(ruta):
    """Llena el índice y los números de página abriendo el documento en Word (solo Windows).

    python-docx solo deja el campo del índice; quien lo calcula es Word. Sin Word instalado, el
    índice se llena a mano con clic derecho > Actualizar campo.
    """
    try:
        import win32com.client
    except ImportError:
        return False
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(ruta))
        # Estilos «TOC 1» y «TOC 2» de Word (-20 y -21): entradas juntas para que el índice quepa en una hoja.
        for estilo in (-20, -21):
            fmt = d.Styles(estilo).ParagraphFormat
            fmt.SpaceBefore = 0
            fmt.SpaceAfter = 0
            fmt.LineSpacingRule = 0  # sencillo
            d.Styles(estilo).Font.Name = "Arial"
            d.Styles(estilo).Font.Size = 11
        for toc in d.TablesOfContents:
            toc.Update()
        d.Fields.Update()
        for toc in d.TablesOfContents:
            toc.Range.Font.Name = "Arial"  # incluso las marcas de párrafo, que Word deja en la fuente del tema
        d.Save()
        d.Close()
        return True
    except Exception as e:  # noqa: BLE001 - el documento ya está guardado; el índice es un extra
        print("No se pudo actualizar el índice con Word:", e)
        return False
    finally:
        word.Quit()


if actualizar_indice(OUT):
    print("índice actualizado con Word")
print("ok", OUT, "· figuras:", fig_n, "· tablas con título:", tab_n, "· pendientes:", len(pend.items))
