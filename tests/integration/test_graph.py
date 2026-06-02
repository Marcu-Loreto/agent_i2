"""Integração do grafo LangGraph: supervisor → agente → finalize (Req 13, 14).

Usa o índice ingerido com embeddings fake e clientes LLM determinísticos
(``FakeLLM``) tanto para a classificação do supervisor quanto para a geração.
Valida roteamento (explícito e por classificação), resposta com fontes,
pedido de esclarecimento com baixa confiança e isolamento entre produtos.
"""

from __future__ import annotations

from src.rag.agents.product_type import ProductType
from src.rag.agents.registry import AgentRegistry
from src.rag.agents.supervisor import CLARIFY_MESSAGE, Supervisor
from src.rag.config import RagSettings
from src.rag.factory import build_retriever
from src.rag.graph.rag_graph import RagGraph
from tests.conftest import FakeLLM


def _graph(
    settings: RagSettings,
    *,
    route_response: str | None = None,
    gen_response: str = "Resposta fundamentada nos trechos recuperados.",
) -> RagGraph:
    retriever = build_retriever(settings)
    supervisor = Supervisor(settings, FakeLLM(response=route_response))
    registry = AgentRegistry(
        settings=settings, retriever=retriever, llm=FakeLLM(response=gen_response)
    )
    return RagGraph(supervisor, registry, settings)


def test_explicit_product_answers_with_sources(ingested_settings: RagSettings) -> None:
    graph = _graph(ingested_settings)
    answer = graph.run("o que é session_timeout?", product=ProductType.ASR)
    assert answer.product == "asr"
    assert answer.answer
    assert answer.sources
    assert all(src.source_url for src in answer.sources)


def test_classification_routes_to_correct_product(ingested_settings: RagSettings) -> None:
    graph = _graph(ingested_settings, route_response='{"product": "tts", "confidence": 0.95}')
    answer = graph.run("como sintetizar fala com SSML?")
    assert answer.product == "tts"
    assert answer.sources
    assert all("/tts/" in src.source_url for src in answer.sources)


def test_low_confidence_requests_clarification(ingested_settings: RagSettings) -> None:
    graph = _graph(ingested_settings, route_response='{"product": "asr", "confidence": 0.1}')
    answer = graph.run("pergunta ambígua sem produto")
    assert answer.answer == CLARIFY_MESSAGE
    assert answer.sources == []


def test_graph_isolation_asr_not_trd(ingested_settings: RagSettings) -> None:
    graph = _graph(ingested_settings)
    answer = graph.run("transcrição de diálogos", product=ProductType.ASR)
    assert answer.product == "asr"
    assert all("/trd/" not in src.source_url for src in answer.sources)
