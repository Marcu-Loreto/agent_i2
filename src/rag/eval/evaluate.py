"""Avaliação de recuperação sobre o golden set (Req 9.3).

Para cada pergunta curada, verifica se a ``source_url`` esperada aparece entre os
trechos recuperados (hit@k) e calcula o MRR (Mean Reciprocal Rank).
"""

from __future__ import annotations

from dataclasses import dataclass

from src.rag.config import RagSettings, get_settings
from src.rag.factory import build_retriever
from src.rag.logging import get_logger
from src.rag.retrieval.hybrid import HybridRetriever
from src.rag.retrieval.qa_cache import load_golden

logger = get_logger(__name__)


@dataclass
class EvalResult:
    product: str
    total: int
    hits: int
    hit_rate: float
    mrr: float


def evaluate_product(
    product: str,
    settings: RagSettings | None = None,
    retriever: HybridRetriever | None = None,
    top_k: int | None = None,
) -> EvalResult:
    settings = settings or get_settings()
    retriever = retriever or build_retriever(settings)
    top_k = top_k or settings.top_k

    entries = load_golden(product)
    if not entries:
        logger.warning("golden_empty", product=product)
        return EvalResult(product=product, total=0, hits=0, hit_rate=0.0, mrr=0.0)

    hits = 0
    reciprocal_ranks = 0.0
    for entry in entries:
        retrieved = retriever.retrieve(product, entry.question, top_k=top_k)
        urls = [rc.chunk.source_url for rc in retrieved]
        rank = _first_rank(urls, entry.source_url)
        if rank is not None:
            hits += 1
            reciprocal_ranks += 1.0 / rank

    total = len(entries)
    result = EvalResult(
        product=product,
        total=total,
        hits=hits,
        hit_rate=hits / total,
        mrr=reciprocal_ranks / total,
    )
    logger.info(
        "evaluate_complete",
        product=product,
        total=total,
        hit_rate=round(result.hit_rate, 4),
        mrr=round(result.mrr, 4),
    )
    return result


def _first_rank(urls: list[str], expected: str) -> int | None:
    """Posição 1-based da primeira URL esperada; None se ausente."""
    if not expected:
        return None
    for i, url in enumerate(urls, start=1):
        if url == expected or expected in url or url in expected:
            return i
    return None
