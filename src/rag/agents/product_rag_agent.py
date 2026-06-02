"""Agente de RAG genérico por produto (Req 6, 7).

Equivalente leve aos agentes concretos: aceita o produto no construtor (string
ou ``ProductType``), útil quando não se quer passar pelo registro. Reaproveita
toda a lógica de recuperação e geração de ``BaseProductAgent``.
"""

from __future__ import annotations

from src.rag.agents.base_product_agent import INSUFFICIENT_ANSWER, BaseProductAgent
from src.rag.agents.llm import LLMClient
from src.rag.agents.product_type import ProductType
from src.rag.config import RagSettings, get_settings
from src.rag.retrieval.hybrid import HybridRetriever
from src.rag.retrieval.qa_cache import QACache

__all__ = ["ProductRagAgent", "INSUFFICIENT_ANSWER"]


class ProductRagAgent(BaseProductAgent):
    def __init__(
        self,
        product: ProductType | str,
        retriever: HybridRetriever,
        llm: LLMClient,
        settings: RagSettings | None = None,
        qa_cache: QACache | None = None,
    ) -> None:
        self.product = (
            product if isinstance(product, ProductType) else ProductType.from_str(product)
        )
        super().__init__(
            retriever=retriever,
            llm=llm,
            settings=settings or get_settings(),
            qa_cache=qa_cache,
        )
