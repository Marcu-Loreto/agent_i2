"""Vector store local em arquivo, baseado em numpy (backend dev padrão).

Satisfaz o Req 10.3 (rodar em dev sem dependências pesadas, índice em arquivo).
Cada produto é persistido em ``<vector_path>/<product>.npz`` (vetores) +
``<product>.jsonl`` (chunks), garantindo isolamento por produto.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from src.rag.models import Chunk, RetrievedChunk


class LocalVectorStore:
    def __init__(self, index_path: Path) -> None:
        self._root = Path(index_path)
        self._root.mkdir(parents=True, exist_ok=True)

    # --- caminhos por produto ---------------------------------------------
    def _vec_file(self, product: str) -> Path:
        return self._root / f"{product}.npz"

    def _meta_file(self, product: str) -> Path:
        return self._root / f"{product}.jsonl"

    # --- carga/persistência ------------------------------------------------
    def _load(self, product: str) -> tuple[dict[str, Chunk], dict[str, np.ndarray]]:
        chunks: dict[str, Chunk] = {}
        vectors: dict[str, np.ndarray] = {}
        meta_file = self._meta_file(product)
        vec_file = self._vec_file(product)
        if not meta_file.exists() or not vec_file.exists():
            return chunks, vectors
        with meta_file.open(encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    chunk = Chunk.model_validate_json(line)
                    chunks[chunk.id] = chunk
        data = np.load(vec_file, allow_pickle=True)
        ids = list(data["ids"])
        mat = data["vectors"]
        for i, cid in enumerate(ids):
            vectors[str(cid)] = mat[i]
        return chunks, vectors

    def _persist(
        self, product: str, chunks: dict[str, Chunk], vectors: dict[str, np.ndarray]
    ) -> None:
        ids = list(chunks.keys())
        with self._meta_file(product).open("w", encoding="utf-8") as fh:
            for cid in ids:
                fh.write(chunks[cid].model_dump_json() + "\n")
        if ids:
            mat = np.vstack([vectors[cid] for cid in ids]).astype(np.float32)
        else:
            mat = np.zeros((0, 0), dtype=np.float32)
        np.savez(self._vec_file(product), ids=np.array(ids, dtype=object), vectors=mat)

    # --- API VectorStore ---------------------------------------------------
    def upsert(self, product: str, chunks: list[Chunk], vectors: list[list[float]]) -> None:
        existing_chunks, existing_vectors = self._load(product)
        for chunk, vec in zip(chunks, vectors, strict=True):
            existing_chunks[chunk.id] = chunk
            existing_vectors[chunk.id] = np.asarray(vec, dtype=np.float32)
        self._persist(product, existing_chunks, existing_vectors)

    def query(
        self,
        product: str,
        vector: list[float],
        top_k: int,
        where: dict[str, str] | None = None,
    ) -> list[RetrievedChunk]:
        chunks, vectors = self._load(product)
        if not chunks:
            return []
        ids = list(chunks.keys())
        mat = np.vstack([vectors[cid] for cid in ids]).astype(np.float32)
        q = np.asarray(vector, dtype=np.float32)
        # Similaridade de cosseno.
        mat_norm = mat / (np.linalg.norm(mat, axis=1, keepdims=True) + 1e-9)
        q_norm = q / (np.linalg.norm(q) + 1e-9)
        sims = mat_norm @ q_norm

        results: list[RetrievedChunk] = []
        order = np.argsort(-sims)
        for idx in order:
            chunk = chunks[ids[idx]]
            if where and not _matches(chunk, where):
                continue
            results.append(RetrievedChunk(chunk=chunk, score=float(sims[idx])))
            if len(results) >= top_k:
                break
        return results

    def delete_missing(self, product: str, keep_ids: set[str]) -> int:
        chunks, vectors = self._load(product)
        to_remove = [cid for cid in chunks if cid not in keep_ids]
        for cid in to_remove:
            chunks.pop(cid, None)
            vectors.pop(cid, None)
        if to_remove:
            self._persist(product, chunks, vectors)
        return len(to_remove)

    def all_chunks(self, product: str) -> list[Chunk]:
        chunks, _ = self._load(product)
        return list(chunks.values())


def _matches(chunk: Chunk, where: dict[str, str]) -> bool:
    """Filtro simples de metadados; ``section_path`` casa por prefixo."""
    meta = chunk.metadata()
    for key, value in where.items():
        actual = meta.get(key, "")
        if key == "section_path":
            if not actual.startswith(value):
                return False
        elif actual != value:
            return False
    return True
