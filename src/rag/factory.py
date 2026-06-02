"""Montagem dos componentes do RAG a partir das configurações.

Centraliza a criação de embedder, vector store, BM25, retriever híbrido,
camada Q&A e agente, evitando duplicação entre CLI, avaliação e testes.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from src.rag.agents.llm import LLMClient, build_llm_client
from src.rag.agents.product_rag_agent import ProductRagAgent
from src.rag.config import RagSettings, get_settings
from src.rag.ingestion.embedder import Embedder, build_embedder
from src.rag.ingestion.pipeline import IngestionPipeline
from src.rag.retrieval.hybrid import HybridRetriever
from src.rag.retrieval.qa_cache import QACache
from src.rag.stores.base import VectorStore, build_vector_store
from src.rag.stores.bm25_index import BM25Index

if TYPE_CHECKING:
    from src.rag.agents.registry import AgentRegistry


def build_pipeline(
    settings: RagSettings | None = None,
    embedder: Embedder | None = None,
    vector_store: VectorStore | None = None,
    bm25: BM25Index | None = None,
) -> IngestionPipeline:
    settings = settings or get_settings()
    embedder = embedder or build_embedder(settings)
    vector_store = vector_store or build_vector_store(settings)
    bm25 = bm25 or BM25Index(settings.index_path())
    return IngestionPipeline(settings, embedder, vector_store, bm25)


def build_retriever(
    settings: RagSettings | None = None,
    embedder: Embedder | None = None,
    vector_store: VectorStore | None = None,
    bm25: BM25Index | None = None,
) -> HybridRetriever:
    settings = settings or get_settings()
    embedder = embedder or build_embedder(settings)
    vector_store = vector_store or build_vector_store(settings)
    bm25 = bm25 or BM25Index(settings.index_path())
    return HybridRetriever(settings, vector_store, bm25, embedder)


def build_agent(
    product: str,
    settings: RagSettings | None = None,
    retriever: HybridRetriever | None = None,
    llm: LLMClient | None = None,
    embedder: Embedder | None = None,
) -> ProductRagAgent:
    settings = settings or get_settings()
    embedder = embedder or build_embedder(settings)
    retriever = retriever or build_retriever(settings, embedder=embedder)
    llm = llm or build_llm_client(settings)
    qa_cache = QACache(settings, embedder) if settings.qa_cache_enabled else None
    return ProductRagAgent(product, retriever, llm, settings=settings, qa_cache=qa_cache)


def build_registry(
    settings: RagSettings | None = None,
    retriever: HybridRetriever | None = None,
    llm: LLMClient | None = None,
    embedder: Embedder | None = None,
) -> "AgentRegistry":
    from src.rag.agents.registry import AgentRegistry

    return AgentRegistry(settings=settings, retriever=retriever, llm=llm, embedder=embedder)
