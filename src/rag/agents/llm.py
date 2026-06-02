"""Cliente de LLM injetável para geração de respostas.

Mantém a geração desacoplada do agente, permitindo um cliente fake nos testes
(sem rede). O provedor real usa o SDK OpenAI (ou endpoint compatível). O modelo
pode ser escolhido por chamada (via ``model_selector``), sem hardcode no agente.
"""

from __future__ import annotations

from typing import Protocol

from tenacity import retry, stop_after_attempt, wait_exponential

from src.rag.config import RagSettings


class LLMClient(Protocol):
    """Interface mínima de geração de texto a partir de system + user."""

    def complete(self, system: str, user: str, model: str | None = None) -> str: ...


class OpenAIChatClient:
    def __init__(self, settings: RagSettings) -> None:
        if not settings.openai_api_key:
            raise RuntimeError(
                "OPENAI_API_KEY ausente. Configure a variável de ambiente para "
                "habilitar a geração de respostas."
            )
        from openai import OpenAI

        self._client = OpenAI(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
        )
        self._default_model = settings.llm_model
        self._temperature = settings.llm_temperature
        self._max_tokens = settings.llm_max_tokens

    @retry(stop=stop_after_attempt(4), wait=wait_exponential(min=1, max=20))
    def complete(self, system: str, user: str, model: str | None = None) -> str:
        resp = self._client.chat.completions.create(
            model=model or self._default_model,
            temperature=self._temperature,
            max_tokens=self._max_tokens,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        )
        return (resp.choices[0].message.content or "").strip()


def build_llm_client(settings: RagSettings) -> LLMClient:
    return OpenAIChatClient(settings)
