"""Fixtures e fakes compartilhados pelos testes do RAG."""

from __future__ import annotations

from pathlib import Path

import pytest

from src.rag.config import RagSettings
from src.rag.ingestion.embedder import FakeEmbedder
from src.rag.models import RetrievedChunk


class FakeLLM:
    """Cliente LLM determinístico: ecoa o número de trechos recebidos."""

    def __init__(self, response: str | None = None) -> None:
        self._response = response
        self.calls: list[tuple[str, str, str | None]] = []

    def complete(self, system: str, user: str, model: str | None = None) -> str:
        self.calls.append((system, user, model))
        if self._response is not None:
            return self._response
        return "Resposta gerada a partir dos trechos."


class FakeRetriever:
    """Retriever que devolve uma lista pré-configurada por produto."""

    def __init__(self, by_product: dict[str, list[RetrievedChunk]] | None = None) -> None:
        self._by_product = by_product or {}

    def retrieve(self, product, question, top_k=None, where=None):  # noqa: ANN001
        return list(self._by_product.get(product, []))


@pytest.fixture
def tmp_settings(tmp_path: Path) -> RagSettings:
    """Settings isoladas em tmp_path, usando embeddings fake (sem rede)."""
    return RagSettings(
        vector_backend="local",
        vector_path=str(tmp_path / "index"),
        embedding_provider="fake",
        fake_embedding_dim=64,
        chunk_max_tokens=120,
        chunk_overlap=20,
        relevance_threshold=0.0,
        prompts_dir="packages/prompts",
    )


@pytest.fixture
def fake_embedder() -> FakeEmbedder:
    return FakeEmbedder(dim=64)
