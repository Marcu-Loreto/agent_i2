"""Testes da recuperação híbrida: RRF, filtro e match exato (Req 5)."""

from __future__ import annotations

from pathlib import Path

import pytest

from src.rag.config import RagSettings
from src.rag.ingestion.embedder import FakeEmbedder
from src.rag.models import Chunk
from src.rag.retrieval.hybrid import HybridRetriever, _reciprocal_rank_fusion
from src.rag.stores.bm25_index import BM25Index
from src.rag.stores.local_store import LocalVectorStore


def _chunk(cid: str, text: str, section: str = "api_rest") -> Chunk:
    return Chunk(
        id=cid,
        product="asr",
        text=text,
        source_url=f"https://x/{cid}.html",
        title=cid,
        section_path=section,
        doc_path=f"{cid}.md",
    )


def test_rrf_ordering() -> None:
    a, b, c = _chunk("a", "x"), _chunk("b", "y"), _chunk("c", "z")
    # 'a' bem ranqueado em ambos -> deve liderar.
    fused = _reciprocal_rank_fusion(
        vector_ranking=[a, b, c],
        lexical_ranking=[a, c, b],
        rrf_k=60,
        weight_vector=1.0,
        weight_lexical=1.0,
    )
    assert fused[0][0].id == "a"


def _build_retriever(tmp_path: Path, chunks: list[Chunk]) -> HybridRetriever:
    settings = RagSettings(
        vector_backend="local",
        vector_path=str(tmp_path / "idx"),
        embedding_provider="fake",
        fake_embedding_dim=64,
        relevance_threshold=0.0,
    )
    embedder = FakeEmbedder(dim=64)
    store = LocalVectorStore(settings.index_path())
    bm25 = BM25Index(settings.index_path())
    vectors = embedder.embed([c.text for c in chunks])
    store.upsert("asr", chunks, vectors)
    bm25.build("asr", chunks)
    return HybridRetriever(settings, store, bm25, embedder)


def test_exact_identifier_match(tmp_path: Path) -> None:
    chunks = [
        _chunk("cfg", "O parâmetro session_timeout controla o tempo de sessão."),
        _chunk("other", "Texto sobre reconhecimento de fala em geral."),
    ]
    retriever = _build_retriever(tmp_path, chunks)
    results = retriever.retrieve("asr", "o que é session_timeout?", top_k=2)
    assert results
    assert results[0].chunk.id == "cfg"


def test_metadata_filter(tmp_path: Path) -> None:
    chunks = [
        _chunk("rest", "conteúdo rest", section="api_rest > methods"),
        _chunk("grpc", "conteúdo grpc", section="api_grpc"),
    ]
    retriever = _build_retriever(tmp_path, chunks)
    results = retriever.retrieve("asr", "conteúdo", top_k=5, where={"section_path": "api_rest"})
    assert results
    assert all(r.chunk.section_path.startswith("api_rest") for r in results)


def test_relevance_threshold_blocks_offtopic(tmp_path: Path) -> None:
    settings = RagSettings(
        vector_backend="local",
        vector_path=str(tmp_path / "idx2"),
        embedding_provider="fake",
        fake_embedding_dim=64,
        relevance_threshold=0.99,  # praticamente impossível
    )
    embedder = FakeEmbedder(dim=64)
    store = LocalVectorStore(settings.index_path())
    bm25 = BM25Index(settings.index_path())
    chunks = [_chunk("a", "termos completamente diferentes aqui")]
    store.upsert("asr", chunks, embedder.embed([c.text for c in chunks]))
    bm25.build("asr", chunks)
    retriever = HybridRetriever(settings, store, bm25, embedder)
    results = retriever.retrieve("asr", "xyzzy plugh foobar", top_k=3)
    assert results == []
