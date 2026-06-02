"""Testes do registro de agentes (Req 12.5)."""

from __future__ import annotations

from src.rag.agents.asr_agent import AsrAgent
from src.rag.agents.product_type import ProductType
from src.rag.agents.registry import AgentRegistry
from src.rag.config import RagSettings
from tests.conftest import FakeLLM, FakeRetriever


def _registry() -> AgentRegistry:
    settings = RagSettings(embedding_provider="fake", prompts_dir="packages/prompts")
    return AgentRegistry(settings=settings, retriever=FakeRetriever({}), llm=FakeLLM())


def test_registry_resolves_all_products() -> None:
    registry = _registry()
    for product in ProductType:
        agent = registry.get(product)
        assert agent.product == product
        assert agent.SYSTEM_PROMPT  # prompt carregado (arquivo ou fallback)


def test_registry_accepts_string() -> None:
    registry = _registry()
    assert isinstance(registry.get("asr"), AsrAgent)


def test_registry_caches_instances() -> None:
    registry = _registry()
    assert registry.get("tts") is registry.get(ProductType.TTS)


def test_prompt_loaded_from_packages() -> None:
    registry = _registry()
    asr = registry.get("asr")
    assert "Reconhecimento de Fala" in asr.SYSTEM_PROMPT
