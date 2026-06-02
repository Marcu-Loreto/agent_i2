"""Agente do produto ASR (Reconhecimento de Fala)."""

from __future__ import annotations

from src.rag.agents.base_product_agent import BaseProductAgent
from src.rag.agents.product_type import ProductType


class AsrAgent(BaseProductAgent):
    product = ProductType.ASR
