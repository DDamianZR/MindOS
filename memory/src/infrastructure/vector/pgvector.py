from typing import Any
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from memory.src.application.ports.vector_store import VectorSearchResult, VectorStorePort
from memory.src.infrastructure.database.models import DbCognitiveObject, DbObjectVersion


class PgVectorStoreRepository(VectorStorePort):
    """
    Implementación concreta de VectorStorePort utilizando pgvector integrado en PostgreSQL
    a través de las columnas de la tabla DbObjectVersion en SQLAlchemy.
    """
    def __init__(self, session: AsyncSession):
        self.session = session

    async def upsert(self, vector_id: str, embedding: list[float], payload: dict[str, Any]) -> None:
        node_id = UUID(vector_id)

        # Buscar la última versión del nodo registrado para asociar el vector
        stmt = (
            select(DbObjectVersion)
            .where(DbObjectVersion.node_id == node_id)
            .order_by(DbObjectVersion.version.desc())
            .limit(1)
        )
        result = await self.session.execute(stmt)
        latest_version = result.scalar_one_or_none()

        if latest_version:
            latest_version.embedding = embedding
            await self.session.flush()

    async def search(
        self,
        query_embedding: list[float],
        limit: int,
        filters: dict[str, Any] | None = None
    ) -> list[VectorSearchResult]:
        # Búsqueda semántica usando el operador de distancia coseno de pgvector (<=>).
        # Seleccionamos también la distancia para convertirla en un score real de similitud.
        distance = DbObjectVersion.embedding.cosine_distance(query_embedding)
        stmt = (
            select(DbObjectVersion, distance.label("distance"))
            .where(DbObjectVersion.embedding.isnot(None))
            .order_by(distance.asc())
            .limit(limit)
        )
        # Mismo filtro que el almacén en memoria: `type` es el tipo del objeto cognitivo. Filtrar
        # aquí y no después evita que los tipos más numerosos desplacen al que se busca.
        object_type = (filters or {}).get("type")
        if object_type:
            stmt = stmt.join(DbCognitiveObject, DbCognitiveObject.id == DbObjectVersion.node_id).where(
                DbCognitiveObject.object_type == object_type
            )
        result = await self.session.execute(stmt)
        rows = result.all()  # tuplas (DbObjectVersion, distance)

        # score = 1 - distancia_coseno  (1.0 = idéntico, hacia -1.0 = opuesto)
        return [
            VectorSearchResult(
                id=str(v.node_id),
                score=1.0 - float(dist),
                payload={
                    "title": v.title,
                    "type": object_type or "note",
                    "metadata": v.metadata_json
                }
            ) for v, dist in rows
        ]

