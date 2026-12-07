"""Embeddings léxicos de desarrollo: textos que comparten términos quedan más cerca que los que no."""
import asyncio
import math

from memory.src.infrastructure.adapters.lexical_embedding import LexicalEmbedding


def _cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b, strict=True))


def _embed(texts: list[str]) -> list[list[float]]:
    return asyncio.run(LexicalEmbedding(768).embed_documents(texts))


def test_vectores_normalizados_y_de_la_dimension_pedida():
    vector, vacio = _embed(["Redes neuronales convolucionales", "de la y el"])
    assert len(vector) == 768
    assert math.isclose(sum(x * x for x in vector), 1.0, rel_tol=1e-9)
    # Solo palabras vacías: vector fijo y unitario, nunca ceros.
    assert math.isclose(sum(x * x for x in vacio), 1.0, rel_tol=1e-9)


def test_comparte_terminos_ignorando_acentos_mayusculas_y_plurales():
    consulta, cercano, lejano = _embed([
        "examen de redes neuronales",
        "Repaso para el EXAMEN: red neuronal convolucional y retropropagación",
        "Receta de chilaquiles verdes para el domingo",
    ])
    assert _cosine(consulta, cercano) > 0.3
    assert _cosine(consulta, cercano) > _cosine(consulta, lejano) + 0.2


def test_es_determinista():
    a, b = _embed(["Tesis de visión por computadora", "Tesis de visión por computadora"])
    assert a == b


def test_las_siglas_de_dos_letras_cuentan():
    consulta, cercano, lejano = _embed([
        "TT",
        "Mi TT en la ESCOM: detección de baches",
        "Receta de chilaquiles verdes para el domingo",
    ])
    assert _cosine(consulta, cercano) > 0.2
    assert _cosine(consulta, lejano) < 0.05
