"""Agente do produto BIO (Biometria de Voz)."""

from __future__ import annotations

from src.rag.agents.base_product_agent import BaseProductAgent
from src.rag.agents.product_type import ProductType


class BioAgent(BaseProductAgent):
    product = ProductType.BIO
