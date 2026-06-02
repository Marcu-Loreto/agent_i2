"""Integração da API REST com TestClient (Req 15).

Cobre: 200 com fontes, 422 para produto inválido, 200 "sem informação" com
``sources: []`` e 500 tratado (sem vazar stack trace). A dependência do grafo é
sobrescrita via ``app.dependency_overrides`` para não exigir rede/LLM real.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import pytest
from fastapi.testclient import TestClient

from src.api.main import app
from src.api.v1.routes.rag import get_rag_graph
from src.rag.agents.base_product_agent import INSUFFICIENT_ANSWER
from src.rag.config import RagSettings
from src.rag.models import RagAnswer, Source


class _StubGraph:
    """Grafo de teste: devolve uma resposta fixa ou levanta um erro."""

    def __init__(self, answer: RagAnswer | None = None, error: Exception | None = None) -> None:
        self._answer = answer
        self._error = error

    def run(self, question: str, product: Any = None, history: Any = None) -> RagAnswer:
        if self._error is not None:
            raise self._error
        assert self._answer is not None
        return self._answer


def _override(graph: Any) -> None:
    app.dependency_overrides[get_rag_graph] = lambda: graph


@pytest.fixture
def client() -> Iterator[TestClient]:
    # Override padrão para que a resolução da dependência nunca construa o grafo
    # real (que exigiria OPENAI_API_KEY).
    _override(_StubGraph(answer=RagAnswer(product="asr", answer="ok", sources=[])))
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_query_returns_200_with_sources(client: TestClient) -> None:
    answer = RagAnswer(
        product="asr",
        answer="O parâmetro controla o tempo de sessão.",
        sources=[Source(source_url="https://docs.example.com/asr/recog.html", title="Config")],
    )
    _override(_StubGraph(answer=answer))
    resp = client.post("/api/v1/rag/query", json={"question": "session_timeout?", "product": "asr"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["product"] == "asr"
    assert body["sources"][0]["source_url"] == "https://docs.example.com/asr/recog.html"


def test_invalid_product_returns_422(client: TestClient) -> None:
    resp = client.post("/api/v1/rag/query", json={"question": "oi", "product": "xpto"})
    assert resp.status_code == 422


def test_no_context_returns_200_empty_sources(client: TestClient) -> None:
    answer = RagAnswer(product="asr", answer=INSUFFICIENT_ANSWER, sources=[])
    _override(_StubGraph(answer=answer))
    resp = client.post(
        "/api/v1/rag/query", json={"question": "algo fora do corpus", "product": "asr"}
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["answer"] == INSUFFICIENT_ANSWER
    assert body["sources"] == []


def test_internal_error_returns_500_without_stacktrace(client: TestClient) -> None:
    _override(_StubGraph(error=RuntimeError("detalhe secreto interno")))
    resp = client.post("/api/v1/rag/query", json={"question": "oi", "product": "asr"})
    assert resp.status_code == 500
    body = resp.json()
    assert "detalhe secreto interno" not in str(body)
    assert body["detail"] == "Erro interno ao processar a consulta."


def test_full_stack_through_http(client: TestClient, ingested_settings: RagSettings) -> None:
    """Integração ponta a ponta via HTTP com grafo real + backend fake."""
    from src.rag.agents.registry import AgentRegistry
    from src.rag.agents.supervisor import Supervisor
    from src.rag.factory import build_retriever
    from src.rag.graph.rag_graph import RagGraph

    retriever = build_retriever(ingested_settings)
    supervisor = Supervisor(ingested_settings, FakeLLMStub())
    registry = AgentRegistry(
        settings=ingested_settings, retriever=retriever, llm=FakeLLMStub("Resposta sobre ASR.")
    )
    _override(RagGraph(supervisor, registry, ingested_settings))

    resp = client.post(
        "/api/v1/rag/query", json={"question": "o que é session_timeout?", "product": "asr"}
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["product"] == "asr"
    assert body["answer"] == "Resposta sobre ASR."
    assert body["sources"]


class FakeLLMStub:
    """LLM determinístico local (evita dependência da fixture de conftest)."""

    def __init__(self, response: str = "resposta") -> None:
        self._response = response

    def complete(self, system: str, user: str, model: str | None = None) -> str:
        return self._response
