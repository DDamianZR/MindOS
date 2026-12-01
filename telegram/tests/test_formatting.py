from telegram.src.application.services.formatting import (
    markdown_to_telegram_html,
    sources_markdown,
    split_message,
)


def test_convierte_negritas_cursivas_y_codigo():
    html = markdown_to_telegram_html("**Entrega** el *viernes*: corre `pytest -k tt`")
    assert html == "<b>Entrega</b> el <i>viernes</i>: corre <code>pytest -k tt</code>"


def test_escapa_html_del_texto_y_del_codigo():
    html = markdown_to_telegram_html("a < b & c\n```python\nif x < 3 and y:\n    pass\n```")
    assert "a &lt; b &amp; c" in html
    assert "<pre>if x &lt; 3 and y:\n    pass</pre>" in html


def test_titulos_vinetas_y_enlaces():
    html = markdown_to_telegram_html("## Pendientes\n- Protocolo TT1\n* [IPN](https://ipn.mx/?a=1&b=2)")
    assert html.startswith("<b>Pendientes</b>")
    assert "• Protocolo TT1" in html
    assert '• <a href="https://ipn.mx/?a=1&amp;b=2">IPN</a>' in html


def test_los_asteriscos_del_codigo_no_se_vuelven_cursivas():
    assert markdown_to_telegram_html("`a*b*c`") == "<code>a*b*c</code>"


def test_split_respeta_el_limite_y_no_pierde_texto():
    paragraphs = [f"Párrafo {i} " + "x" * 80 for i in range(30)]
    chunks = split_message("\n\n".join(paragraphs), limit=500)
    assert all(len(c) <= 500 for c in chunks)
    assert sum(c.count("Párrafo") for c in chunks) == 30


def test_split_corta_una_linea_demasiado_larga():
    chunks = split_message("y" * 1200, limit=500)
    assert [len(c) for c in chunks] == [500, 500, 200]


def test_fuentes_sin_repetir_y_con_enlace_para_la_web():
    text = sources_markdown([
        {"kind": "memory", "node_id": "n1", "title": "Decisión: YOLOv8s"},
        {"kind": "memory", "node_id": "n1", "title": "Decisión: YOLOv8s"},
        {"kind": "web", "url": "https://arxiv.org/abs/1", "title": "Paper"},
        {"kind": "memory", "node_id": "n2", "title": ""},
    ])
    assert text == "**Fuentes**\n- Decisión: YOLOv8s\n- [Paper](https://arxiv.org/abs/1)"


def test_sin_fuentes_no_hay_seccion():
    assert sources_markdown([]) == ""
