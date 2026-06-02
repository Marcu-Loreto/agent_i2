"""Interface comum dos vector stores com isolamento por produto (Req 4)."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from src.rag.models import Chunk, RetrievedChunk


@runtime_checkable
class VectorStore(Protocol):
    """Contrato de um vector store particionado por produto (namespace)."""

    def upsert(self, product: str, chunks: list[Chunk], vectors: list[list[float]]) -> None:
        """Insere/atualiza chunks de um produto de forma idempotente (por id)."""
        ...

    def query(
        self,
        product: str,
        vector: list[float],
        top_k: int,
        where: dict[str, str] | None = None,
    ) -> list[RetrievedChunk]:
        """Recupera os ``top_k`` mais similares dentro do namespace do produto."""
        ...

    def delete_missing(self, product: str, keep_ids: set[str]) -> int:
        """Remove chunks do produto cujo id não esteja em ``keep_ids``."""
        ...

    def all_chunks(self, product: str) -> list[Chunk]:
        """Retorna todos os chunks de um produto (usado para construir o BM25)."""
        ...


def build_vector_store(settings: "object") -> VectorStore:  # noqa: ANN001 - evita import cíclico
    """Fábrica de vector store conforme ``RAG_VECTOR_BACKEND``."""
    from src.rag.config import RagSettings

    assert isinstance(settings, RagSettings)
    backend = settings.vector_backend.lower()
    if backend == "local":
        from src.rag.stores.local_store import LocalVectorStore

        return LocalVectorStore(settings.index_path())
    if backend == "chroma":
        from src.rag.stores.chroma_store import ChromaVectorStore

        return ChromaVectorStore(settings.index_path())
    if backend == "pgvector":
        from src.rag.stores.pgvector_store import PgVectorStore

        if not settings.database_url:
            raise RuntimeError("RAG_VECTOR_BACKEND=pgvector requer DATABASE_URL configurada.")
        return PgVectorStore(settings.database_url)
    raise ValueError(f"vector_backend desconhecido: {backend!r}")
