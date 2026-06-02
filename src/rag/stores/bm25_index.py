"""Índice lexical BM25 por produto (Req 5).

A tokenização preserva identificadores técnicos (``session_timeout``,
``RestSynthesizeSSML``, ``ws_codes``) para que termos exatos sejam recuperáveis.
O índice é persistido por produto e reconstruído a partir dos chunks indexados.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi

from src.rag.models import Chunk

# Mantém letras/dígitos/underscore juntos; preserva identificadores compostos.
_TOKEN_RE = re.compile(r"[A-Za-z0-9_]+")


def tokenize(text: str) -> list[str]:
    """Tokeniza preservando identificadores; mantém variações com underscore.

    Para ``session_timeout`` gera ``["session_timeout", "session", "timeout"]``,
    permitindo casar tanto o identificador exato quanto partes dele.
    """
    tokens: list[str] = []
    for match in _TOKEN_RE.findall(text.lower()):
        tokens.append(match)
        if "_" in match:
            tokens.extend(part for part in match.split("_") if part)
    return tokens


class BM25Index:
    """Índice BM25 em memória, por produto, com persistência em disco."""

    def __init__(self, index_path: Path) -> None:
        self._root = Path(index_path)
        self._root.mkdir(parents=True, exist_ok=True)
        self._cache: dict[str, tuple[BM25Okapi, list[Chunk]]] = {}

    def _file(self, product: str) -> Path:
        return self._root / f"{product}.bm25.jsonl"

    def build(self, product: str, chunks: list[Chunk]) -> None:
        """(Re)constrói e persiste o índice de um produto."""
        with self._file(product).open("w", encoding="utf-8") as fh:
            for chunk in chunks:
                fh.write(chunk.model_dump_json() + "\n")
        self._cache.pop(product, None)

    def _load(self, product: str) -> tuple[BM25Okapi, list[Chunk]] | None:
        if product in self._cache:
            return self._cache[product]
        path = self._file(product)
        if not path.exists():
            return None
        chunks: list[Chunk] = []
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    chunks.append(Chunk.model_validate_json(line))
        if not chunks:
            return None
        corpus = [tokenize(c.text) for c in chunks]
        bm25 = BM25Okapi(corpus)
        self._cache[product] = (bm25, chunks)
        return self._cache[product]

    def search(self, product: str, query: str, top_n: int) -> list[tuple[Chunk, float]]:
        """Retorna os ``top_n`` chunks mais relevantes lexicalmente."""
        loaded = self._load(product)
        if loaded is None:
            return []
        bm25, chunks = loaded
        scores = bm25.get_scores(tokenize(query))
        ranked = sorted(zip(chunks, scores, strict=True), key=lambda x: x[1], reverse=True)
        return [(chunk, float(score)) for chunk, score in ranked[:top_n] if score > 0]
