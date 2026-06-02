"""Endpoints REST do RAG sob ``/api/v1/rag`` (Req 15).

- ``product`` inválido → 422 com mensagem clara.
- Sem contexto suficiente → 200 com resposta padrão e ``sources: []``.
- Erro interno → 500 tratado, sem vazar stack trace (detalhe apenas no log).
"""

from __future__ import annotations

from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from src.rag.agents.product_type import ProductType
from src.rag.graph.rag_graph import RagGraph, build_rag_graph
from src.rag.logging import get_logger

logger = get_logger(__name__)

router = APIRouter(prefix="/rag", tags=["rag"])


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1)
    product: str | None = None
    session_id: str | None = None


class SourceModel(BaseModel):
    source_url: str
    title: str


class QueryResponse(BaseModel):
    product: str
    answer: str
    sources: list[SourceModel] = Field(default_factory=list)
    used_cache: bool = False


@lru_cache
def _default_graph() -> RagGraph:
    return build_rag_graph()


def get_rag_graph() -> RagGraph:
    """Dependência do grafo; sobrescrevível nos testes via dependency_overrides."""
    return _default_graph()


@router.post("/query", response_model=QueryResponse)
def query(req: QueryRequest, graph: RagGraph = Depends(get_rag_graph)) -> QueryResponse:
    # Valida o produto explícito (Req 15.3).
    product: ProductType | None = None
    if req.product is not None:
        try:
            product = ProductType.from_str(req.product)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    try:
        result = graph.run(req.question, product=product)
    except Exception as exc:  # noqa: BLE001 - 500 tratado, sem vazar stack trace
        logger.error("api_query_error", error=str(exc))
        raise HTTPException(
            status_code=500, detail="Erro interno ao processar a consulta."
        ) from exc

    return QueryResponse(
        product=result.product,
        answer=result.answer,
        sources=[SourceModel(source_url=s.source_url, title=s.title) for s in result.sources],
        used_cache=result.used_cache,
    )
