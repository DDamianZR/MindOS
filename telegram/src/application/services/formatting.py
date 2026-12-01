"""
Del Markdown que escribe el asistente al HTML reducido que acepta Telegram.

Telegram solo entiende un subconjunto de etiquetas (`b`, `i`, `code`, `pre`, `a`, ...) y rechaza
el mensaje entero si una no cierra. Por eso se trocea el texto en Markdown, por párrafos, y cada
trozo se convierte por separado: así ninguna etiqueta queda partida entre dos mensajes.
"""
import html
import re
from typing import Any

# Telegram corta en 4096 caracteres; se deja margen para las etiquetas que agrega la conversión.
MESSAGE_LIMIT = 3500
MAX_SOURCES = 6

_FENCE = re.compile(r"```[^\n`]*\n(.*?)```", re.DOTALL)
_INLINE_CODE = re.compile(r"`([^`\n]+)`")
_HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*$", re.MULTILINE)
_BULLET = re.compile(r"^(\s*)[-*+]\s+", re.MULTILINE)
_BOLD = re.compile(r"\*\*(.+?)\*\*|__(.+?)__", re.DOTALL)
_ITALIC = re.compile(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])")
_LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")
_RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$", re.MULTILINE)


def markdown_to_telegram_html(markdown: str) -> str:
    stash: list[str] = []

    def _keep(fragment: str) -> str:
        stash.append(fragment)
        return f"\x00{len(stash) - 1}\x00"

    text = _FENCE.sub(lambda m: _keep(f"<pre>{html.escape(m.group(1).rstrip())}</pre>"), markdown)
    text = _INLINE_CODE.sub(lambda m: _keep(f"<code>{html.escape(m.group(1))}</code>"), text)
    text = html.escape(text, quote=False)

    text = _RULE.sub("", text)
    text = _HEADING.sub(r"<b>\1</b>", text)
    text = _BULLET.sub(r"\1• ", text)
    text = _LINK.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', text)
    text = _BOLD.sub(lambda m: f"<b>{m.group(1) or m.group(2)}</b>", text)
    text = _ITALIC.sub(r"<i>\1</i>", text)

    return re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], text).strip()


def split_message(text: str, limit: int = MESSAGE_LIMIT) -> list[str]:
    """Trocea por párrafos; si un párrafo no cabe, por líneas; si una línea no cabe, a la fuerza."""
    chunks: list[str] = []
    current = ""
    for block in _pieces(text.strip(), limit):
        candidate = f"{current}\n\n{block}" if current else block
        if len(candidate) <= limit:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = block
    if current:
        chunks.append(current)
    return chunks


def _pieces(text: str, limit: int) -> list[str]:
    pieces: list[str] = []
    for paragraph in re.split(r"\n\s*\n", text):
        if len(paragraph) <= limit:
            pieces.append(paragraph)
            continue
        for line in paragraph.split("\n"):
            while len(line) > limit:
                pieces.append(line[:limit])
                line = line[limit:]
            pieces.append(line)
    return [p for p in pieces if p.strip()]


def sources_markdown(sources: list[dict[str, Any]], limit: int = MAX_SOURCES) -> str:
    """Las fuentes que consultó el asistente, sin repetir: notas de la memoria y páginas web."""
    seen: set[str] = set()
    lines: list[str] = []
    for source in sources:
        key = str(source.get("node_id") or source.get("url") or source.get("title") or "")
        title = str(source.get("title") or "").strip()
        if not key or not title or key in seen:
            continue
        seen.add(key)
        url = source.get("url")
        if source.get("kind") == "web" and isinstance(url, str) and url.startswith("http"):
            lines.append(f"- [{title}]({url})")
        else:
            lines.append(f"- {title}")
        if len(lines) == limit:
            break
    if not lines:
        return ""
    return "**Fuentes**\n" + "\n".join(lines)
