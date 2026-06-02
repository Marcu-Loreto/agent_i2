"""Seleção de LLM por complexidade da tarefa (Req 12.4).

Evita hardcode do modelo nos agentes: a escolha vem da config
(``RAG_MODEL_STRATEGY`` + modelos simples/complexo).
"""

from __future__ import annotations

from typing import Literal

from src.rag.config import RagSettings

Complexity = Literal["simple", "complex"]


def select_model(settings: RagSettings, complexity: Complexity) -> str:
    """Retorna o nome do modelo conforme a estratégia configurada.

    - ``simple``  → força o modelo simples.
    - ``complex`` → força o modelo complexo.
    - ``auto``    → usa o modelo adequado à complexidade da tarefa.
    """
    strategy = settings.model_strategy.lower()
    if strategy == "simple":
        return settings.llm_model_simple
    if strategy == "complex":
        return settings.llm_model_complex
    # auto
    return settings.llm_model_complex if complexity == "complex" else settings.llm_model_simple
