"""Provedores de embeddings plugáveis (Req 3).

- ``openai``: usa o SDK oficial, em lotes, com retry/backoff (tenacity).
- ``hf``: ``sentence-transformers`` self-hosted (opcional, ex.: bge-m3/e5).
- ``fake``: embedding determinístico por hashing, sem rede (testes/offline).

Nunca registra valores de chaves de API (Req 11.3).
"""

from __future__ import annotations

import hashlib
import math
from typing import Protocol

from tenacity import retry, stop_after_attempt, wait_exponential

from src.rag.config import RagSettings
from src.rag.logging import get_logger

logger = get_logger(__name__)


class Embedder(Protocol):
    """Interface de geração de embeddings."""

    dim: int

    def embed(self, texts: list[str]) -> list[list[float]]: ...

    def embed_query(self, text: str) -> list[float]: ...


class FakeEmbedder:
    """Embedding determinístico por hashing (bag-of-tokens normalizado).

    Captura sinal lexical suficiente para tornar a recuperação testável sem
    qualquer acesso de rede.
    """

    def __init__(self, dim: int = 256) -> None:
        self.dim = dim

    def _vec(self, text: str) -> list[float]:
        vec = [0.0] * self.dim
        for token in text.lower().split():
            h = int(hashlib.md5(token.encode()).hexdigest(), 16)  # noqa: S324
            vec[h % self.dim] += 1.0
        norm = math.sqrt(sum(v * v for v in vec)) or 1.0
        return [v / norm for v in vec]

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [self._vec(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self._vec(text)


class OpenAIEmbedder:
    """Embeddings via API OpenAI (ou endpoint compatível), em lotes."""

    # Dimensões conhecidas dos modelos OpenAI mais comuns.
    _KNOWN_DIMS = {
        "text-embedding-3-large": 3072,
        "text-embedding-3-small": 1536,
        "text-embedding-ada-002": 1536,
    }

    def __init__(self, settings: RagSettings) -> None:
        if not settings.openai_api_key:
            raise RuntimeError(
                "OPENAI_API_KEY ausente. Configure a variável de ambiente ou use "
                "RAG_EMBEDDING_PROVIDER=fake para rodar offline."
            )
        from openai import OpenAI

        self._client = OpenAI(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
        )
        self._model = settings.embedding_model
        self._batch_size = settings.embedding_batch_size
        self.dim = self._KNOWN_DIMS.get(self._model, 0)

    @retry(stop=stop_after_attempt(5), wait=wait_exponential(min=1, max=30))
    def _embed_batch(self, batch: list[str]) -> list[list[float]]:
        resp = self._client.embeddings.create(model=self._model, input=batch)
        return [item.embedding for item in resp.data]

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        for start in range(0, len(texts), self._batch_size):
            batch = texts[start : start + self._batch_size]
            batch_vecs = self._embed_batch(batch)
            vectors.extend(batch_vecs)
            logger.info("embedding_batch", model=self._model, size=len(batch))
        if vectors and not self.dim:
            self.dim = len(vectors[0])
        return vectors

    def embed_query(self, text: str) -> list[float]:
        return self._embed_batch([text])[0]


class HuggingFaceEmbedder:
    """Embeddings self-hosted via sentence-transformers (opcional)."""

    def __init__(self, settings: RagSettings) -> None:
        from sentence_transformers import SentenceTransformer

        self._model = SentenceTransformer(settings.embedding_model)
        self.dim = int(self._model.get_sentence_embedding_dimension())

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [v.tolist() for v in self._model.encode(texts, normalize_embeddings=True)]

    def embed_query(self, text: str) -> list[float]:
        return self._model.encode([text], normalize_embeddings=True)[0].tolist()


def build_embedder(settings: RagSettings) -> Embedder:
    """Fábrica de embedder conforme ``RAG_EMBEDDING_PROVIDER``."""
    provider = settings.embedding_provider.lower()
    if provider == "fake":
        return FakeEmbedder(dim=settings.fake_embedding_dim)
    if provider == "openai":
        return OpenAIEmbedder(settings)
    if provider == "hf":
        return HuggingFaceEmbedder(settings)
    raise ValueError(f"embedding_provider desconhecido: {provider!r}")
