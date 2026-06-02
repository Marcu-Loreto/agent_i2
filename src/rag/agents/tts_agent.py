"""Agente do produto TTS (Texto-Fala)."""

from __future__ import annotations

from src.rag.agents.base_product_agent import BaseProductAgent
from src.rag.agents.product_type import ProductType


class TtsAgent(BaseProductAgent):
    product = ProductType.TTS
