"""Estado tipado do grafo de RAG (Req 14.1)."""

from __future__ import annotations

from typing import TypedDict

from src.rag.agents.product_type import ProductType
from src.rag.models import RetrievedChunk, Source


class RagState(TypedDict, total=False):
    question: str
    product: ProductType | None  # informado ou resolvido pelo supervisor
    route_confidence: float
    needs_clarification: bool
    retrieved: list[RetrievedChunk]
    answer: str
    sources: list[Source]
    used_cache: bool
    history: list[dict[str, str]]  # multi-turno opcional
    error: str | None
