"""Agente do produto TRD (Transcrição de Diálogos)."""

from __future__ import annotations

from src.rag.agents.base_product_agent import BaseProductAgent
from src.rag.agents.product_type import ProductType


class TrdAgent(BaseProductAgent):
    product = ProductType.TRD
