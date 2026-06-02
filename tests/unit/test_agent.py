"""Testes do agente de produto: fontes, dedup e "sem informação" (Req 6, 7)."""

from __future__ import annotations

from src.rag.agents.base_product_agent import INSUFFICIENT_ANSWER
from src.rag.agents.product_rag_agent import ProductRagAgent
from src.rag.config import RagSettings
from src.rag.models import Chunk, RetrievedChunk
from tests.conftest import FakeLLM, FakeRetriever


def _rc(cid: str, url: str) -> RetrievedChunk:
    return RetrievedChunk(
        chunk=Chunk(
            id=cid, product="asr", text=f"texto {cid}", source_url=url, title=cid
        ),
        score=1.0,
    )


def _settings() -> RagSettings:
    return RagSettings(embedding_provider="fake", prompts_dir="packages/prompts")


def test_answer_includes_sources() -> None:
    retriever = FakeRetriever({"asr": [_rc("a", "https://x/a.html")]})
    agent = ProductRagAgent("asr", retriever, FakeLLM(), settings=_settings())
    ans = agent.answer("pergunta")
    assert ans.product == "asr"
    assert ans.sources[0].source_url == "https://x/a.html"


def test_sources_deduplicated() -> None:
    retriever = FakeRetriever(
        {"asr": [_rc("a", "https://x/dup.html"), _rc("b", "https://x/dup.html")]}
    )
    agent = ProductRagAgent("asr", retriever, FakeLLM(), settings=_settings())
    ans = agent.answer("pergunta")
    assert len(ans.sources) == 1


def test_insufficient_when_empty() -> None:
    agent = ProductRagAgent("asr", FakeRetriever({}), FakeLLM(), settings=_settings())
    ans = agent.answer("pergunta")
    assert ans.answer == INSUFFICIENT_ANSWER
    assert ans.sources == []


def test_uses_complex_model() -> None:
    retriever = FakeRetriever({"asr": [_rc("a", "https://x/a.html")]})
    llm = FakeLLM()
    agent = ProductRagAgent("asr", retriever, llm, settings=_settings())
    agent.answer("pergunta")
    # model_selector auto -> tarefa "complex" usa o modelo complexo.
    assert llm.calls[0][2] == _settings().llm_model_complex
