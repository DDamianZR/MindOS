import hashlib
import math
import re
import unicodedata

from memory.src.application.ports.embedding import EmbeddingPort

# Palabras vacías frecuentes en español e inglés: no aportan tema y harían que todo se parezca.
_STOPWORDS = frozenset("""
a al algo algun alguna algunas alguno algunos ante antes aqui asi aun bien cada como con contra
cual cuales cuando de del desde donde dos el ella ellas ellos en entre era eran es esa esas ese
eso esos esta estaba estan estar estas este esto estos fue fueron ha hace hacer han hasta hay la
las le les lo los mas me mi mis mismo muy nada ni no nos o otra otras otro otros para pero poco
por porque que quien se sea ser si sin sobre solo son su sus tambien tan tanto te tengo tiene
todo todos tu tus un una uno unos y ya yo and are for from has have how its not the this that
was what when where which with you your an as at be by do if in is it of on or so to we
""".split())

_TOKEN = re.compile(r"[a-z0-9]+")


def _normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def _stem(token: str) -> str:
    # Recorte mínimo de plurales para que «redes» y «red», «modelos» y «modelo» coincidan.
    if len(token) > 4 and token.endswith("es"):
        return token[:-2]
    if len(token) > 3 and token.endswith("s"):
        return token[:-1]
    return token


class LexicalEmbedding(EmbeddingPort):
    """
    Embeddings léxicos por hashing de términos, para desarrollo local sin Ollama.

    A diferencia de `MockEmbedding` (un vector derivado del MD5 del texto completo, útil solo
    para que los tests sean deterministas), aquí dos textos que comparten palabras quedan cerca
    en el espacio vectorial, así que la búsqueda y las consultas cognitivas devuelven resultados
    con sentido. No captura sinónimos ni semántica: para eso está `nomic-embed-text` vía Ollama.
    """

    def __init__(self, dimension: int = 768):
        self.dimension = dimension

    async def embed_query(self, text: str) -> list[float]:
        return self._vectorize(text)

    async def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._vectorize(t) for t in texts]

    def _terms(self, text: str) -> list[str]:
        tokens = [_stem(t) for t in _TOKEN.findall(_normalize(text))]
        # Desde 2 letras para conservar siglas como «TT», «IA» o «ML»; las palabras vacías de
        # dos letras («de», «el», «in», «of»…) ya están en la lista.
        return [t for t in tokens if len(t) > 1 and t not in _STOPWORDS]

    def _vectorize(self, text: str) -> list[float]:
        counts: dict[str, int] = {}
        for term in self._terms(text):
            counts[term] = counts.get(term, 0) + 1

        vector = [0.0] * self.dimension
        for term, count in counts.items():
            digest = hashlib.md5(term.encode("utf-8")).digest()
            index = int.from_bytes(digest[:4], "little") % self.dimension
            sign = 1.0 if digest[4] & 1 else -1.0
            vector[index] += sign * (1.0 + math.log(count))

        magnitude = math.sqrt(sum(x * x for x in vector))
        if magnitude == 0:
            # Texto sin términos útiles: un vector fijo evita dividir entre cero en el coseno.
            vector[0] = 1.0
            return vector
        return [x / magnitude for x in vector]

# Fin del módulo lexical_embedding
