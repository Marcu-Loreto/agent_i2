"""Registro/fábrica de agentes de produto (Req 12.5).

Resolve ``ProductType`` → instância de ``BaseProductAgent``, injetando o
retriever híbrido (compartilhado), o cliente LLM e a camada Q&A opcional.
"""

from __future__ import annotations

from src.rag.agents.asr_agent import AsrAgent
from src.rag.agents.base_product_agent import BaseProductAgent
from src.rag.agents.bio_agent import BioAgent
from src.rag.agents.llm import LLMClient, build_llm_client
from src.rag.agents.product_type import ProductType
from src.rag.agents.trd_agent import TrdAgent
from src.rag.agents.tts_agent import TtsAgent
from src.rag.config import RagSettings, get_settings
from src.rag.ingestion.embedder import Embedder, build_embedder
from src.rag.retrieval.hybrid import HybridRetriever
from src.rag.retrieval.qa_cache import QACache

_AGENT_CLASSES: dict[ProductType, type[BaseProductAgent]] = {
    ProductType.ASR: AsrAgent,
    ProductType.BIO: BioAgent,
    ProductType.TRD: TrdAgent,
    ProductType.TTS: TtsAgent,
}


class AgentRegistry:
    """Cria e cacheia uma instância de agente por produto."""

    def __init__(
        self,
        settings: RagSettings | None = None,
        retriever: HybridRetriever | None = None,
        llm: LLMClient | None = None,
        embedder: Embedder | None = None,
    ) -> None:
        from src.rag.factory import build_retriever

        self._settings = settings or get_settings()
        embedder = embedder or build_embedder(self._settings)
        self._retriever = retriever or build_retriever(self._settings, embedder=embedder)
        self._llm = llm or build_llm_client(self._settings)
        self._qa_cache = (
            QACache(self._settings, embedder) if self._settings.qa_cache_enabled else None
        )
        self._instances: dict[ProductType, BaseProductAgent] = {}

    def get(self, product: ProductType | str) -> BaseProductAgent:
        if isinstance(product, str):
            product = ProductType.from_str(product)
        if product not in self._instances:
            agent_cls = _AGENT_CLASSES[product]
            self._instances[product] = agent_cls(
                retriever=self._retriever,
                llm=self._llm,
                settings=self._settings,
                qa_cache=self._qa_cache,
            )
        return self._instances[product]

    def products(self) -> list[ProductType]:
        return list(_AGENT_CLASSES.keys())
