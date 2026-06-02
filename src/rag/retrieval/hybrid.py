"""Recuperação híbrida: vetorial + BM25 fundidos por RRF (Req 5).

O Reciprocal Rank Fusion combina os rankings sem precisar normalizar escalas de
score distintas. A relevância (insuficiência de informação) é decidida pela
similaridade de cosseno vetorial máxima frente a ``relevance_threshold``.
"""

from __future__ import annotations

from src.rag.config import RagSettings
from src.rag.ingestion.embedder import Embedder
from src.rag.logging import get_logger
from src.rag.models import Chunk, RetrievedChunk
from src.rag.stores.base import VectorStore
from src.rag.stores.bm25_index import BM25Index

logger = get_logger(__name__)


class HybridRetriever:
    def __init__(
        self,
        settings: RagSettings,
        vector_store: VectorStore,
        bm25: BM25Index,
        embedder: Embedder,
    ) -> None:
        self._settings = settings
        self._vector = vector_store
        self._bm25 = bm25
        self._embedder = embedder

    def retrieve(
        self,
        product: str,
        query: str,
        top_k: int | None = None,
        where: dict[str, str] | None = None,
    ) -> list[RetrievedChunk]:
        s = self._settings
        top_k = top_k or s.top_k
        fetch = top_k * 2

        query_vec = self._embedder.embed_query(query)
        vector_hits = self._vector.query(product, query_vec, fetch, where=where)
        lexical_hits = self._bm25.search(product, query, fetch)
        if where:  # BM25 não filtra metadados; aplica pós-filtro.
            lexical_hits = [(c, sc) for c, sc in lexical_hits if _matches(c, where)]

        # Limiar de relevância pela melhor similaridade vetorial (Req 6.3).
        max_vec_sim = max((rc.score for rc in vector_hits), default=0.0)
        if not vector_hits and not lexical_hits:
            return []
        if vector_hits and max_vec_sim < s.relevance_threshold and not lexical_hits:
            logger.info(
                "below_relevance_threshold",
                product=product,
                max_vector_sim=round(max_vec_sim, 4),
                threshold=s.relevance_threshold,
            )
            return []

        fused = _reciprocal_rank_fusion(
            vector_ranking=[rc.chunk for rc in vector_hits],
            lexical_ranking=[c for c, _ in lexical_hits],
            rrf_k=s.rrf_k,
            weight_vector=s.weight_vector,
            weight_lexical=s.weight_lexical,
        )
        results = [RetrievedChunk(chunk=chunk, score=score) for chunk, score in fused[:top_k]]
        logger.info(
            "retrieve",
            product=product,
            vector_hits=len(vector_hits),
            lexical_hits=len(lexical_hits),
            returned=len(results),
        )
        return results


def _matches(chunk: Chunk, where: dict[str, str]) -> bool:
    meta = chunk.metadata()
    for key, value in where.items():
        actual = meta.get(key, "")
        if key == "section_path":
            if not actual.startswith(value):
                return False
        elif actual != value:
            return False
    return True


def _reciprocal_rank_fusion(
    vector_ranking: list[Chunk],
    lexical_ranking: list[Chunk],
    rrf_k: int,
    weight_vector: float,
    weight_lexical: float,
) -> list[tuple[Chunk, float]]:
    """Funde dois rankings por RRF: score = Σ peso / (rrf_k + rank)."""
    scores: dict[str, float] = {}
    chunks_by_id: dict[str, Chunk] = {}

    for rank, chunk in enumerate(vector_ranking):
        scores[chunk.id] = scores.get(chunk.id, 0.0) + weight_vector / (rrf_k + rank + 1)
        chunks_by_id[chunk.id] = chunk
    for rank, chunk in enumerate(lexical_ranking):
        scores[chunk.id] = scores.get(chunk.id, 0.0) + weight_lexical / (rrf_k + rank + 1)
        chunks_by_id.setdefault(chunk.id, chunk)

    ordered = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    return [(chunks_by_id[cid], score) for cid, score in ordered]
