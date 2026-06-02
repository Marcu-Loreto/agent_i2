"""Vector store baseado em ChromaDB (backend dev opcional).

Uma coleção por produto (``rag_<product>``) garante isolamento (Req 4). O
``chromadb`` é importado de forma preguiçosa para não ser dependência obrigatória.
"""

from __future__ import annotations

from pathlib import Path

from src.rag.models import Chunk, RetrievedChunk


class ChromaVectorStore:
    def __init__(self, index_path: Path) -> None:
        import chromadb

        Path(index_path).mkdir(parents=True, exist_ok=True)
        self._client = chromadb.PersistentClient(path=str(index_path))

    def _collection(self, product: str):  # noqa: ANN202 - tipo do chromadb
        return self._client.get_or_create_collection(
            name=f"rag_{product}", metadata={"hnsw:space": "cosine"}
        )

    def upsert(self, product: str, chunks: list[Chunk], vectors: list[list[float]]) -> None:
        if not chunks:
            return
        col = self._collection(product)
        col.upsert(
            ids=[c.id for c in chunks],
            embeddings=vectors,
            documents=[c.text for c in chunks],
            metadatas=[c.metadata() for c in chunks],
        )

    def query(
        self,
        product: str,
        vector: list[float],
        top_k: int,
        where: dict[str, str] | None = None,
    ) -> list[RetrievedChunk]:
        col = self._collection(product)
        chroma_where = _to_chroma_where(where)
        res = col.query(
            query_embeddings=[vector],
            n_results=top_k,
            where=chroma_where or None,
            include=["documents", "metadatas", "distances"],
        )
        results: list[RetrievedChunk] = []
        ids = res.get("ids", [[]])[0]
        docs = res.get("documents", [[]])[0]
        metas = res.get("metadatas", [[]])[0]
        dists = res.get("distances", [[]])[0]
        for cid, text, meta, dist in zip(ids, docs, metas, dists, strict=False):
            chunk = Chunk(id=cid, text=text, **_meta_fields(meta))
            # distância de cosseno -> similaridade
            results.append(RetrievedChunk(chunk=chunk, score=1.0 - float(dist)))
        return results

    def delete_missing(self, product: str, keep_ids: set[str]) -> int:
        col = self._collection(product)
        existing = col.get(include=[]).get("ids", [])
        to_remove = [cid for cid in existing if cid not in keep_ids]
        if to_remove:
            col.delete(ids=to_remove)
        return len(to_remove)

    def all_chunks(self, product: str) -> list[Chunk]:
        col = self._collection(product)
        res = col.get(include=["documents", "metadatas"])
        chunks: list[Chunk] = []
        for cid, text, meta in zip(
            res.get("ids", []), res.get("documents", []), res.get("metadatas", []), strict=False
        ):
            chunks.append(Chunk(id=cid, text=text, **_meta_fields(meta)))
        return chunks


def _meta_fields(meta: dict[str, str]) -> dict[str, str]:
    return {
        "product": meta.get("product", ""),
        "source_url": meta.get("source_url", ""),
        "title": meta.get("title", ""),
        "section_path": meta.get("section_path", ""),
        "doc_path": meta.get("doc_path", ""),
    }


def _to_chroma_where(where: dict[str, str] | None) -> dict[str, object]:
    """Converte o filtro simples para a sintaxe do Chroma (igualdade exata)."""
    if not where:
        return {}
    clauses = [{k: {"$eq": v}} for k, v in where.items()]
    return clauses[0] if len(clauses) == 1 else {"$and": clauses}
