"""Camada Q&A curada opcional (Req 9).

Carrega pares pergunta/resposta de ``data/golden/<product>.jsonl`` e, quando
habilitada, retorna a resposta curada se a similaridade com a pergunta do usuário
ficar acima de ``qa_cache_threshold``. É complementar e desativável; o motor
principal continua sendo a busca vetorial.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from pydantic import BaseModel

from src.rag.config import RagSettings
from src.rag.ingestion.embedder import Embedder
from src.rag.logging import get_logger

logger = get_logger(__name__)

DEFAULT_GOLDEN_DIR = Path(__file__).resolve().parent.parent / "data" / "golden"


class QAEntry(BaseModel):
    question: str
    answer: str
    source_url: str = ""
    title: str = ""


def load_golden(product: str, golden_dir: Path = DEFAULT_GOLDEN_DIR) -> list[QAEntry]:
    """Carrega o golden set de um produto (``.jsonl``); vazio se não existir."""
    path = golden_dir / f"{product}.jsonl"
    if not path.exists():
        return []
    entries: list[QAEntry] = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                entries.append(QAEntry.model_validate_json(line))
    return entries


def _cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=False))
    na = math.sqrt(sum(x * x for x in a)) or 1.0
    nb = math.sqrt(sum(y * y for y in b)) or 1.0
    return dot / (na * nb)


class QACache:
    def __init__(
        self,
        settings: RagSettings,
        embedder: Embedder,
        golden_dir: Path = DEFAULT_GOLDEN_DIR,
    ) -> None:
        self._settings = settings
        self._embedder = embedder
        self._golden_dir = golden_dir
        self._cache: dict[str, list[tuple[QAEntry, list[float]]]] = {}

    def _entries(self, product: str) -> list[tuple[QAEntry, list[float]]]:
        if product not in self._cache:
            entries = load_golden(product, self._golden_dir)
            vectors = self._embedder.embed([e.question for e in entries]) if entries else []
            self._cache[product] = list(zip(entries, vectors, strict=True))
        return self._cache[product]

    def lookup(self, product: str, question: str) -> QAEntry | None:
        """Retorna a entrada curada se houver match acima do limiar; senão None."""
        if not self._settings.qa_cache_enabled:
            return None
        entries = self._entries(product)
        if not entries:
            return None
        q_vec = self._embedder.embed_query(question)
        best_entry: QAEntry | None = None
        best_score = 0.0
        for entry, vec in entries:
            score = _cosine(q_vec, vec)
            if score > best_score:
                best_score, best_entry = score, entry
        if best_entry and best_score >= self._settings.qa_cache_threshold:
            logger.info("qa_cache_hit", product=product, score=round(best_score, 4))
            return best_entry
        return None
