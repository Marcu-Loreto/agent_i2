"""Integração do pipeline de ingestão e isolamento por produto (Req 1, 4, 8).

Exercita loader → chunker → embedder (fake) → vector store local → BM25 sobre
um corpus sintético com os quatro produtos, e valida o isolamento de namespace:
uma consulta em ``asr`` jamais retorna chunk de ``trd`` (ou de qualquer outro).
"""

from __future__ import annotations

import json

from src.rag.config import PRODUCTS, RagSettings
from src.rag.factory import build_pipeline, build_retriever


def test_pipeline_indexes_every_product(integration_settings: RagSettings) -> None:
    pipeline = build_pipeline(integration_settings)
    for product in PRODUCTS:
        report = pipeline.ingest_product(product, rebuild=True)
        assert report.docs_read >= 1
        assert report.chunks_indexed >= 1
        assert report.embedding_failures == 0


def test_retrieval_returns_relevant_chunk(ingested_settings: RagSettings) -> None:
    retriever = build_retriever(ingested_settings)
    results = retriever.retrieve("asr", "o que é session_timeout?", top_k=3)
    assert results
    assert any("session_timeout" in rc.chunk.text for rc in results)


def test_namespace_isolation_per_product(ingested_settings: RagSettings) -> None:
    """Cada namespace só devolve chunks do próprio produto (Req 4.1, 4.2)."""
    retriever = build_retriever(ingested_settings)
    mixed_query = "reconhecimento transcrição biometria síntese"
    for product in PRODUCTS:
        results = retriever.retrieve(product, mixed_query, top_k=5)
        assert results, f"esperava resultados para o produto {product}"
        assert all(rc.chunk.product == product for rc in results)


def test_asr_query_never_returns_trd(ingested_settings: RagSettings) -> None:
    """Consulta em ``asr`` com termos de TRD não vaza fonte de TRD (Req 5.5)."""
    retriever = build_retriever(ingested_settings)
    results = retriever.retrieve("asr", "transcrição de diálogos em texto", top_k=5)
    assert all(rc.chunk.product == "asr" for rc in results)
    assert not any("/trd/" in rc.chunk.source_url for rc in results)


def test_index_meta_written_per_product(ingested_settings: RagSettings) -> None:
    meta_path = ingested_settings.index_path() / "index_meta.json"
    assert meta_path.exists()
    data = json.loads(meta_path.read_text(encoding="utf-8"))
    for product in PRODUCTS:
        assert product in data
        assert data[product]["chunk_count"] >= 1
        assert data[product]["embedding_provider"] == "fake"


def test_reindex_is_idempotent(integration_settings: RagSettings) -> None:
    """Reindexar não duplica chunks nem deixa obsoletos para trás (Req 4.4)."""
    pipeline = build_pipeline(integration_settings)
    first = pipeline.ingest_product("asr", rebuild=True)
    second = pipeline.ingest_product("asr", rebuild=False)
    assert first.chunks_indexed == second.chunks_indexed
    assert second.removed_obsolete == 0
