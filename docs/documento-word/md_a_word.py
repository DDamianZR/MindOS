"""Pasa la sección «Contenido» de un borrador en Markdown a párrafos de Word.

Soporta lo que usan los artefactos Markdown de `proyMindOS/`: títulos, párrafos, listas
(con un nivel de anidación), tablas, bloques de código, citas y formato en línea (negritas,
cursivas, código y enlaces).

Los `[[PENDIENTE: …]]` no se resuelven aquí: las preguntas de reflexión se juntan por
responsable para el anexo y en el texto queda una marca resaltada; los datos que faltan
quedan resaltados como «Por completar».
"""
import re
from pathlib import Path

from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

REPO = "https://github.com/DDamianZR/MindOS/blob/master/"
PEND = re.compile(r"\[\[PENDIENTE(?::\s*(.*?))?\]\]", re.S)
INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|(?<![\w*])\*[^*\s][^*]*\*(?![\w*])|<https?://[^>]+>|⟦P\d+⟧)")
# Sección del documento de cada diagrama de la consola (los enlaces /diagrams?d=<slug> de los borradores).
_CATALOGO = Path(__file__).resolve().parents[2] / "dashboard/src/content/diagrams.ts"
SECCION_DIAGRAMA = dict(re.findall(r'"slug": "([^"]+)", "section": "([^"]+)"', _CATALOGO.read_text(encoding="utf-8")))
REFLEXION = ("qué cambiarías", "decisión de diseño y por qué", "con tus palabras", "justifica", "defiende")


def contenido(path: Path) -> str:
    """Lo que hay entre «## Contenido» y la siguiente sección que no forma parte del artefacto."""
    s = path.read_text(encoding="utf-8")
    m = re.search(r"^## Contenido\s*$(.*?)(?=^## (?:Archivos|Referencias|Uso de IA)\s*$|\Z)", s, re.M | re.S)
    return (m.group(1) if m else s).strip()


class Pendientes:
    """Junta los pendientes por responsable y artefacto."""

    def __init__(self):
        self.items = []  # (responsable, artefacto, tipo, texto)

    def add(self, resp, artefacto, texto):
        texto = (texto or "").strip()
        tipo = "reflexion" if (texto.startswith("¿") or any(k in texto.lower() for k in REFLEXION)) else "dato"
        self.items.append((resp, artefacto, tipo, texto))
        n = sum(1 for r, *_ in self.items if r == resp)
        return tipo, n


def _link(par, text, url):
    r_id = par.part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True
    )
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color")
    c.set(qn("w:val"), "1F5FBF")
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(c)
    rpr.append(u)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    run.append(t)
    h.append(run)
    par._p.append(h)


class Render:
    def __init__(self, doc, pendientes: Pendientes, size=10.5):
        self.doc = doc
        self.pend = pendientes
        self.size = size
        self.ancho_cm = 16.5
        self.diagrama = None  # función(n, pie, ruta, intro) que coloca un diagrama
        self.imagen = None  # función(pie, ruta, metadatos) para imágenes Markdown comunes
        self.tabla = None  # función(filas, metadatos) para tablas con formato especial
        self.aviso = None  # función(tipo, texto) para notas y advertencias
        self.pasos = None  # función(items) para listas numeradas con el número como texto
        self.sangria_codigo = Pt(14)
        self.marks = {}

    # ---------- en línea ----------
    def _prep(self, text, resp, artefacto):
        """Cambia cada PENDIENTE por una marca ⟦Pn⟧ y guarda su texto."""
        def rep(m):
            tipo, n = self.pend.add(resp, artefacto, m.group(1))
            key = f"⟦P{len(self.marks)}⟧"
            self.marks[key] = (tipo, n, resp, m.group(1))
            return key
        return PEND.sub(rep, text)

    def inline(self, par, text, size=None, bold=False):
        size = size or self.size
        for piece in INLINE.split(text):
            if not piece:
                continue
            r = None
            if piece.startswith("⟦P"):
                tipo, n, resp, body = self.marks[piece]
                if tipo == "reflexion":
                    r = par.add_run(f"[Le toca a {resp}: punto {n} del anexo A]")
                else:
                    r = par.add_run(f"[Falta{': ' + body.strip() if body else ''}]")
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                r.font.size = Pt(size - 1)
                continue
            if piece.startswith("**"):
                r = par.add_run(piece[2:-2])
                r.bold = True
            elif piece.startswith("`"):
                r = par.add_run(piece[1:-1])
                r.font.name = "Arial"
                r.font.size = Pt(size - 1.5)
                r.font.color.rgb = RGBColor(0x33, 0x33, 0x55)
                continue
            elif piece.startswith("[") and "](" in piece:
                m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", piece)
                label, url = m.group(1).strip("`"), m.group(2)
                if url.startswith("http"):
                    _link(par, label, url)
                    continue
                if url.startswith("/diagrams?d=") and url.split("=")[1] in SECCION_DIAGRAMA:
                    r = par.add_run(f"{label} (figura de la sección {SECCION_DIAGRAMA[url.split('=')[1]]})")
                else:
                    r = par.add_run(label)
            elif piece.startswith("<http"):
                _link(par, piece[1:-1], piece[1:-1])
                continue
            elif piece.startswith("*") and piece.endswith("*"):
                r = par.add_run(piece[1:-1])
                r.italic = True
            else:
                r = par.add_run(piece)
            r.font.size = Pt(size)
            if bold:
                r.bold = True

    # ---------- bloques ----------
    def table(self, rows, resp, art, shade, word_meta=None):
        if self.tabla and word_meta:
            self.tabla(rows, word_meta)
            return
        t = self.doc.add_table(rows=len(rows), cols=max(len(r) for r in rows))
        t.style = "Table Grid"
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                cell = t.cell(i, j)
                cell.text = ""
                par = cell.paragraphs[0]
                par.paragraph_format.space_after = Pt(0)
                self.inline(par, self._prep(val.replace("<br>", " ").replace("<br/>", " "), resp, art),
                            size=self.size - 1.5, bold=(i == 0))
                if i == 0:
                    shade(cell, "D9D9D9")
        # Columnas proporcionales a lo que traen: las cortas (ID, prioridad) no se comen el ancho.
        ncols = len(t.columns)
        peso = []
        for j in range(ncols):
            largos = [len(r[j]) if j < len(r) else 0 for r in rows]
            medio = sum(largos) / len(largos)
            peso.append(min(max(medio, max(largos[:1] + [0]) * 0.8, 4), 70) + 3)
        total = sum(peso)
        ancho = self.ancho_cm
        for row in t.rows:
            for j, cell in enumerate(row.cells[:ncols]):
                cell.width = Cm(ancho * peso[j] / total)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)

    def render(self, md, resp, artefacto, base_level, shade):
        lines = md.splitlines()
        n_diag = 0
        imagen_diagrama = re.compile(r"!\[([^\]]*)\]\(([^)]*(?:capturas|diagramas)/[^)]+\.png)\)")
        imagen_markdown = re.compile(r'!\[([^\]]*)\]\(([^)\s]+\.png)(?:\s+"([^"]*)")?\)')
        word_table = None
        i = 0
        while i < len(lines):
            line = lines[i]
            s = line.strip()
            if not s or s == "---":
                i += 1
                continue
            meta_table = re.fullmatch(
                r"<!--\s*word-table:\s*caption=(.*?);\s*widths=([\d.,\s]*)\s*-->", s
            )
            if meta_table:
                word_table = {
                    "caption": meta_table.group(1).strip() or None,
                    "widths": [float(value) for value in meta_table.group(2).split(",") if value.strip()],
                }
                i += 1
                continue
            match_imagen = imagen_markdown.fullmatch(s)
            if match_imagen and self.imagen:
                self.imagen(match_imagen.group(1), match_imagen.group(2), match_imagen.group(3) or "")
                i += 1
                continue
            match_diagrama = imagen_diagrama.fullmatch(s)
            if match_diagrama and self.diagrama:
                # Captura de draw.io de un diagrama del borrador: va en su propia página.
                n_diag += 1
                self.diagrama(n_diag, match_diagrama.group(1), match_diagrama.group(2), None)
                i += 1
                continue
            if s.startswith("```"):
                code = []
                i += 1
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    code.append(lines[i])
                    i += 1
                par = self.doc.add_paragraph()
                par.paragraph_format.left_indent = self.sangria_codigo
                r = par.add_run("\n".join(code))
                r.font.name = "Arial"
                r.font.size = Pt(8.5)
                i += 1
                continue
            if s.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    row = lines[i].strip()
                    if not re.match(r"^\|[\s\-|:]+\|$", row):
                        cells = re.split(r"(?<!\\)\|", row.strip("|"))
                        rows.append([c.strip().replace("\\|", "|") for c in cells])
                    i += 1
                self.table(rows, resp, artefacto, shade, word_table)
                word_table = None
                continue
            m = re.match(r"^(#{2,6})\s+(.*)$", s)
            if m:
                level = min(9, base_level + len(m.group(1)) - 3)
                self.doc.add_heading(re.sub(r"`", "", m.group(2)), level=max(1, level))
                i += 1
                continue
            if s.startswith("!["):
                i += 1
                continue
            if s.startswith(">"):
                text = s.lstrip("> ")
                while i + 1 < len(lines) and lines[i + 1].strip().startswith(">"):
                    i += 1
                    text += " " + lines[i].strip().lstrip("> ")
                aviso = re.fullmatch(r"\*\*(Nota|Cuidado)\.\*\*\s*(.*)", text)
                if aviso and self.aviso:
                    self.aviso(aviso.group(1), aviso.group(2))
                    i += 1
                    continue
                par = self.doc.add_paragraph()
                par.paragraph_format.left_indent = Pt(18)
                self.inline(par, self._prep(text, resp, artefacto))
                for r in par.runs:
                    r.italic = True
                i += 1
                continue
            if self.pasos and re.match(r"^\s*\d+[.)]\s+", line):
                items = []
                while i < len(lines):
                    paso = re.match(r"^\s*\d+[.)]\s+(.*)$", lines[i])
                    if not paso:
                        break
                    items.append(paso.group(1))
                    i += 1
                self.pasos(items)
                continue
            lm = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", line)
            if lm:
                indent = len(lm.group(1).replace("\t", "    "))
                numbered = lm.group(2)[0].isdigit()
                text = lm.group(3)
                while i + 1 < len(lines) and lines[i + 1].startswith(" " * (indent + 2)) and lines[i + 1].strip() \
                        and not re.match(r"^\s*([-*]|\d+[.)])\s+", lines[i + 1]):
                    i += 1
                    text += " " + lines[i].strip()
                style = ("List Number" if numbered else "List Bullet") + (" 2" if indent >= 2 else "")
                par = self.doc.add_paragraph(style=style)
                self.inline(par, self._prep(text, resp, artefacto))
                i += 1
                continue
            text = s
            while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(
                r"^\s*(#|\||```|>|[-*]\s|\d+[.)]\s|!\[)", lines[i + 1]
            ) and lines[i + 1].strip() != "---":
                i += 1
                text += " " + lines[i].strip()
            siguiente = i + 1
            while siguiente < len(lines) and not lines[siguiente].strip():
                siguiente += 1
            match_diagrama = imagen_diagrama.fullmatch(lines[siguiente].strip()) if siguiente < len(lines) else None
            if text.startswith("Cómo se lee:") and match_diagrama and self.diagrama:
                n_diag += 1
                self.diagrama(n_diag, match_diagrama.group(1), match_diagrama.group(2), text)
                i = siguiente + 1
                continue
            par = self.doc.add_paragraph()
            self.inline(par, self._prep(text, resp, artefacto))
            i += 1
