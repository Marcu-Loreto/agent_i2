"""Supervisor de roteamento de produto (Req 13).

- Se o ``product`` vem explícito na requisição, roteia direto, sem classificar.
- Caso contrário, classifica a pergunta via LLM (prompt ``rag_supervisor.md``)
  retornando o produto e uma confiança em [0, 1].
- Abaixo do limiar de confiança, sinaliza ambiguidade (pedido de esclarecimento).
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from src.rag.agents.llm import LLMClient
from src.rag.agents.product_type import PRODUCT_DISPLAY_NAMES, ProductType
from src.rag.config import RagSettings
from src.rag.logging import get_logger
from src.rag.model_selector import select_model

logger = get_logger(__name__)

CLARIFY_MESSAGE = (
    "Não consegui identificar com segurança a qual produto (ASR, BIO, TRD ou TTS) "
    "sua pergunta se refere. Poderia especificar o produto?"
)

_DEFAULT_SUPERVISOR_PROMPT = (
    "Você classifica perguntas sobre produtos de fala da CPQD em um destes "
    "produtos: asr (Reconhecimento de Fala), bio (Biometria de Voz), trd "
    "(Transcrição de Diálogos), tts (Texto-Fala).\n"
    "Responda APENAS um JSON no formato "
    '{"product": "<asr|bio|trd|tts>", "confidence": <0..1>}. '
    "Sem texto adicional."
)


@dataclass
class RouteDecision:
    product: ProductType | None
    confidence: float
    needs_clarification: bool = False


class Supervisor:
    def __init__(self, settings: RagSettings, llm: LLMClient) -> None:
        self._settings = settings
        self._llm = llm

    def _load_prompt(self) -> str:
        path = self._settings.prompts_path() / "rag_supervisor.md"
        if path.exists():
            return path.read_text(encoding="utf-8").strip()
        return _DEFAULT_SUPERVISOR_PROMPT

    def route(self, question: str, product: ProductType | str | None = None) -> RouteDecision:
        # Caminho explícito: roteia direto, sem classificação (Req 13.1).
        if product is not None:
            resolved = (
                product if isinstance(product, ProductType) else ProductType.from_str(product)
            )
            logger.info("route", product=resolved.value, confidence=1.0, mode="explicit")
            return RouteDecision(product=resolved, confidence=1.0)

        # Caminho por classificação via LLM (Req 13.2).
        decision = self._classify(question)
        if (
            decision.product is None
            or decision.confidence < self._settings.route_confidence_threshold
        ):
            logger.info(
                "route",
                product=decision.product.value if decision.product else None,
                confidence=round(decision.confidence, 4),
                mode="classify",
                needs_clarification=True,
            )
            return RouteDecision(
                product=decision.product,
                confidence=decision.confidence,
                needs_clarification=True,
            )
        logger.info(
            "route",
            product=decision.product.value,
            confidence=round(decision.confidence, 4),
            mode="classify",
        )
        return decision

    def _classify(self, question: str) -> RouteDecision:
        model = select_model(self._settings, "simple")
        try:
            raw = self._llm.complete(self._load_prompt(), question, model=model)
            data = _parse_json(raw)
            product = ProductType.from_str(str(data["product"]))
            confidence = float(data.get("confidence", 0.0))
            return RouteDecision(product=product, confidence=confidence)
        except Exception as exc:  # noqa: BLE001 - classificação tolerante a falha
            logger.warning("route_classify_failed", error=str(exc))
            return RouteDecision(product=None, confidence=0.0, needs_clarification=True)


def _parse_json(raw: str) -> dict[str, object]:
    """Extrai o objeto JSON da resposta do LLM, tolerando cercas de código."""
    text = raw.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if "\n" in text:
            text = text.split("\n", 1)[1]
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1:
        text = text[start : end + 1]
    parsed = json.loads(text)
    if not isinstance(parsed, dict):
        raise ValueError("resposta de classificação não é um objeto JSON")
    return parsed
