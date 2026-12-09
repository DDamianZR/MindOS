"""Arma el documento Word de entregables de MindOS.

    python docs/documento-word/generar_documento.py

Junta tres cosas:
- Los artefactos de las carpetas de `proyMindOS/` (la sección «Contenido» de cada uno),
  pasados a Word con `md_a_word.py`. Sus `[[PENDIENTE]]` quedan resaltados y reunidos en el anexo A.
- Las imágenes distribuidas en las carpetas de cada artefacto: las de la consola salen del Dashboard
  en local con la demo cargada (`scripts/dev_stack.py` + `scripts/demo_escom.py`) y las de diagramas
  son capturas de draw.io con cada archivo editable a su lado.
- El manual de usuario, la sección «Contenido» de `Implementación/manual-de-usuario/README.md`.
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
ENTREGABLES = HERE.parents[1] / "proyMindOS"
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
        if rel.parts[:2] == ("VideoEntrega", "video"):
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
        raise RuntimeError(f"Hay imágenes con nombres duplicados bajo proyMindOS/: {detalle}")
    return indice


IMAGENES = _indice_imagenes()


def _imagen(nombre):
    try:
        return IMAGENES[nombre]
    except KeyError as exc:
        raise FileNotFoundError(f"No se encontró una imagen llamada {nombre}.png bajo proyMindOS/") from exc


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
    def poner(n, _caption=None, _target=None, _intro=None):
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


def _diagrama_markdown(_n, caption, target, intro):
    name = Path(target).stem
    if name == "d-algoritmo":
        if COMPLETO:
            _orient(False)
        img(name, caption, max_h=21 if COMPLETO else 15)
        return
    if not COMPLETO:
        if intro:
            p(intro)
        img(name, caption, max_h=11.5)
        return
    _orient(True)
    if intro:
        p(intro)
    img(name, caption, max_h=LAND_H_CM if intro else 15.5, max_w=LAND_W_CM)
    _orient(False)


def _imagen_markdown(caption, target, metadata):
    match = re.search(r"(?:^|\s)max_h=([0-9]+(?:\.[0-9]+)?)", metadata)
    max_h = float(match.group(1)) if match else MAX_H_CM
    img(Path(target).stem, caption, max_h=max_h)


def _tabla_markdown(rows, metadata):
    table(rows[0], rows[1:], widths=metadata["widths"] or None, caption=metadata["caption"])


def _aviso_markdown(tipo, texto):
    (nota if tipo == "Nota" else ojo)(texto)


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
              diagramas=True, diagramas_markdown=False, imagenes_markdown=False, formato_manual=False,
              mostrar_responsable=True, conservar_codigo_corto=False):
    """Un artefacto con la persona a cargo. En la versión corta, solo `partes`."""
    global _con_diagramas
    path = ENTREGABLES / ruta
    resp = _responsable(path)
    R.diagrama = _diagrama_markdown if diagramas_markdown else _diagrama_de(nombre_anterior)
    R.imagen = _imagen_markdown if imagenes_markdown else None
    R.tabla = _tabla_markdown if formato_manual else None
    R.aviso = _aviso_markdown if formato_manual else None
    R.pasos = pasos if formato_manual else None
    # El ejemplo de código del manual iba con sangría de 0,6 cm; el resto de los bloques se queda en 14 pt.
    R.sangria_codigo = Cm(0.6) if formato_manual else Pt(14)
    _con_diagramas = diagramas
    doc.add_heading(_num(titulo), level=nivel)
    if mostrar_responsable:
        meta = doc.add_paragraph()
        texto = f"Responsable: {resp}" if not COMPLETO else f"Responsable: {resp}  ·  Archivo: proyMindOS/{ruta}"
        r = meta.add_run(texto)
        r.font.size = Pt(10)
        r.italic = True
    if intro:
        p(intro)
    md = contenido(path)
    solo_corto = re.compile(r"<!-- SOLO_CORTO_INICIO -->(.*?)<!-- SOLO_CORTO_FIN -->", re.S)
    md = solo_corto.sub("" if COMPLETO else lambda match: match.group(1), md)
    solo_completo = re.compile(r"<!-- SOLO_COMPLETO_INICIO -->(.*?)<!-- SOLO_COMPLETO_FIN -->", re.S)
    cerca = re.compile(r"^```.*?^```", re.M | re.S)

    def _version_completa(match):
        bloque = match.group(1)
        if COMPLETO:
            return bloque
        # D.7 escribe el JSON con doc.add_paragraph, no con una función que la versión corta se salta.
        # El resto de ese tramo no entra; el bloque de código sí, y en el mismo lugar del texto.
        if conservar_codigo_corto:
            codigos = cerca.findall(bloque)
            if codigos:
                return "\n" + "\n\n".join(codigos) + "\n"
        return ""

    md = solo_completo.sub(_version_completa, md)
    if not COMPLETO:
        # Lo que falta escribir se queda en el borrador y en la versión completa; aquí no estorba.
        md = recortar(_PEND_MD.sub("", md), partes, preambulo, max_filas)
    R.render(md, resp, titulo, base_level=nivel + 1, shade=shade)
    _con_diagramas = True
    R.imagen = None
    R.tabla = None
    R.aviso = None
    R.pasos = None
    R.sangria_codigo = Pt(14)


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
                    "documento: cada artefacto completo está en su carpeta numerada bajo proyMindOS/."),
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
artefacto("Requerimientos/2.01-vision-del-producto/README.md", "2.1 Visión del producto", "vision-del-producto",
          partes=["Enunciado de visión", "Design the Product Box"], preambulo=False)
artefacto("Requerimientos/2.02-stakeholders/README.md", "2.2 Definición de stakeholders", "stakeholders", partes=["Registro"], preambulo=False,
          max_filas=6)
artefacto("Requerimientos/2.03-actores/README.md", "2.3 Definición de actores", "actores", partes=["Tabla de actores"],
          preambulo=False, diagramas=False)
artefacto("Requerimientos/2.04-srs/README.md", "2.4 Especificación de requerimientos de software (SRS)", "srs",
          partes=["1. Propósito", "2. Alcance", "4.4 Restricciones"])
if not COMPLETO:
    p("Los 30 requerimientos funcionales y los 22 no funcionales, cada uno con su avance, están en la tabla de "
      "la sección 2.8.")
artefacto("Requerimientos/2.05-reglas-de-negocio/README.md", "2.5 Reglas de negocio", "reglas-de-negocio", partes=["RN-01", "RN-07"])
if not COMPLETO:
    _rn = re.findall(r"^### (RN-\d+) (.+)$", contenido(ENTREGABLES / "Requerimientos/2.05-reglas-de-negocio/README.md"), re.M)
    table(["Id", "Regla"], [[i, t] for i, t in _rn], widths=[1.8, 14.2], caption="Las 18 reglas de negocio")
artefacto("Requerimientos/2.06-mapa-de-caracteristicas/README.md", "2.6 Características de alto nivel: mapa de características", "mapa-de-caracteristicas",
          partes=[])
artefacto("Requerimientos/2.07-backlog-y-tablero/README.md", "2.7 Gestión del proyecto: backlog y tablero", "backlog-y-tablero",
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

artefacto("ModAnalisis/3.01-modelo-de-ambiente/README.md", "3.1 Modelo de ambiente", "modelo-de-ambiente",
          partes=["1. La persona", "3. System Landscape"], preambulo=False)

artefacto("ModAnalisis/3.02-modelo-de-contexto/README.md", "3.2 Modelo de contexto", "modelo-de-contexto",
          diagramas_markdown=True, mostrar_responsable=False)
artefacto("ModAnalisis/3.03-casos-de-uso/README.md", "3.3 Características de alto nivel: casos de uso",
          "casos-de-uso", diagramas_markdown=True, mostrar_responsable=False)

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

artefacto("ModAnalisis/3.05-modelo-de-dominio/README.md", "3.5 Modelo de dominio", "modelo-de-dominio",
          diagramas_markdown=True, mostrar_responsable=False)

artefacto("ModAnalisis/3.06-diccionario-de-datos/README.md", "3.6 Diccionario de datos", "diccionario-de-datos",
          partes=["3. Memory"], preambulo=False)
corto_omite()
diagrama("d-diccionario", "Diagrama del diccionario de datos.")
corto_omite(False)

artefacto("ModAnalisis/3.07-especificacion-de-casos-de-uso/README.md",
          "3.7 Especificación de requerimientos de los casos de uso", "especificacion-de-casos-de-uso",
          mostrar_responsable=False)
artefacto("ModAnalisis/3.07-especificacion-de-casos-de-uso/cu-01-capturar.md", "CU-01 Capturar conocimiento", "especificacion-cu-01-capturar", nivel=3,
          partes=["Flujo básico", "Flujos de excepción"], preambulo=False)
corto_omite()
artefacto("ModAnalisis/3.07-especificacion-de-casos-de-uso/cu-02-buscar.md", "CU-02 Buscar", "especificacion-cu-02-buscar", nivel=3)
artefacto("ModAnalisis/3.07-especificacion-de-casos-de-uso/cu-03-preguntar-asistente.md", "CU-03 Preguntar al asistente", "especificacion-cu-03-preguntar-asistente", nivel=3)
artefacto("ModAnalisis/3.07-especificacion-de-casos-de-uso/cu-04-resolver-aprobacion.md", "CU-04 Resolver una aprobación", "especificacion-cu-04-resolver-aprobacion", nivel=3)
artefacto("ModAnalisis/3.07-especificacion-de-casos-de-uso/cu-05-programar-rutina.md", "CU-05 Programar una rutina", "especificacion-cu-05-programar-rutina", nivel=3)
corto_omite(False)

artefacto("ModAnalisis/3.08-modelo-de-comportamiento/README.md", "3.8 Modelo de comportamiento",
          "modelo-de-comportamiento", diagramas_markdown=True, mostrar_responsable=False)
artefacto("ModAnalisis/3.09-algoritmos/README.md", "3.9 Algoritmos", "algoritmos", diagramas_markdown=True,
          mostrar_responsable=False)

artefacto("ModAnalisis/3.10-flujo-de-navegacion/README.md", "3.10 Flujo de navegación", "flujo-de-navegacion", partes=["2. Máquina de estados"],
          preambulo=False)
artefacto("ModAnalisis/3.11-storyboard/README.md", "3.11 Storyboard", "storyboard", partes=[])
diagrama("d-storyboard", "Storyboard: capturar y recuperar.")
page_break()

# ======================================================================
# 4. DISEÑO
# ======================================================================
h1("4. Modelo de diseño")
artefacto("ModDiseño/4.01-estilo-arquitectonico/README.md", "4.1 Estilo arquitectónico", "estilo-arquitectonico",
          partes=["1. El estilo que tiene", "2. El estilo de Bruegge"], preambulo=False)
diagrama("d-arquitectura", "Diagrama de microservicios (estilo arquitectónico).",
         "Cómo se lee: Traefik es la única entrada (puertos 80 y 443) y pasa todo al Gateway, que autentica y "
         "reparte a Memory, Agents, Comms y el servidor MCP. PostgreSQL y Redis solo los ven los servicios.")

corto_omite()
artefacto("ModDiseño/4.02-modelo-de-objetos/README.md", "4.2 Modelo de objetos", "modelo-de-objetos",
          diagramas_markdown=True, mostrar_responsable=False)
corto_omite(False)

artefacto("ModDiseño/4.03-modelo-de-robustez/README.md", "4.3 Modelo de robustez", "modelo-de-robustez", partes=["CU-01 Capturar"],
          preambulo=False)

artefacto("ModDiseño/4.04-modelo-de-interaccion/README.md", "4.4 Modelo de interacción y dinámico",
          "modelo-de-interaccion", diagramas_markdown=True, mostrar_responsable=False)

artefacto("ModDiseño/4.05-componentes/README.md", "4.5 Componentes de software", "componentes",
          partes=["1. Componentes por servicio"], preambulo=False)
corto_omite()
diagrama("d-componentes-c4", "Diagrama de componentes C4 del servicio Memory.")
corto_omite(False)
diagrama("d-componentes", "Diagrama de componentes UML del sistema.")

artefacto("ModDiseño/4.06-modelo-de-despliegue/README.md", "4.6 Modelo de despliegue", "modelo-de-despliegue",
          partes=["1. Despliegue de las presentaciones"], preambulo=False)
diagrama("d-despliegue", "Diagrama de despliegue.")

artefacto("ModDiseño/4.07-diseno-de-gui/README.md", "4.7 Diseño de la interfaz (GUI)", "diseno-de-gui",
          partes=["/assistant"], preambulo=False)
page_break()

# ======================================================================
# 5. IMPLEMENTACIÓN Y PRUEBAS
# ======================================================================
h1("5. Implementación y pruebas")
artefacto("Implementación/5.01-codigo/README.md", "5.1 Código", "clases-de-codigo", partes=["1. Deduplicación"])
artefacto("Implementación/5.02-pruebas/README.md", "5.2 Pruebas", "pruebas", partes=["Cuántas hay"])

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

artefacto("Implementación/5.03-repositorio-de-versiones/README.md", "5.3 Repositorio de versiones",
          "repositorio-de-versiones", mostrar_responsable=False)
page_break()

# ======================================================================
# 6. MANUAL DE USUARIO
# ======================================================================
artefacto(
    "Implementación/manual-de-usuario/README.md",
    "6. Manual de usuario",
    "manual-de-usuario",
    nivel=1,
    imagenes_markdown=True,
    formato_manual=True,
    mostrar_responsable=False,
    conservar_codigo_corto=True,
)
page_break()
# ======================================================================
# 7. PRODUCTO FUNCIONANDO
# ======================================================================
h1("7. El producto funcionando")
corto_omite()
artefacto("VideoEntrega/7.01-capturas-y-diapositivas/README.md", "7.1 Plan de capturas y diapositivas", "capturas-y-diapositivas")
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
                                       "carpetas numeradas de `proyMindOS/`, que así lo dicen en su encabezado); para pasar el "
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
    "artefacto bajo `proyMindOS/`. Para editarlo: "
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
