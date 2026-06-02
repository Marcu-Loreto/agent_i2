"""Classe-base dos agentes de produto (Req 12.2, 6, 7).

Análoga a ``BaseReportAgent`` do projeto: cada agente concreto fixa
``product`` (um ``ProductType``) e seu ``SYSTEM_PROMPT`` (carregado de
``packages/prompts/rag_<product>.md``). A recuperação do RAG é exposta como uma
ferramenta amarrada ao namespace do produto, garantindo isolamento (Req 4.2).
"""

from __future__ import annotations

from pathlib import Path

from src.rag.agents.llm import LLMClient
from src.rag.agents.product_type import PRODUCT_DISPLAY_NAMES, ProductType
from src.rag.config import RagSettings
from src.rag.logging import get_logger
from src.rag.model_selector import select_model
from src.rag.models import RagAnswer, RetrievedChunk, Source
from src.rag.retrieval.hybrid import HybridRetriever
from src.rag.retrieval.qa_cache import QACache

logger = get_logger(__name__)

INSUFFICIENT_ANSWER = "Não há informação suficiente na documentação para responder a essa pergunta."

# Fallback de prompt quando o arquivo em packages/prompts não existe.
_DEFAULT_SYSTEM_PROMPT = (
    "Você é um assistente técnico especializado na documentação do produto CPQD "
    "{product_name}. Responda SEMPRE em Português do Brasil (pt-BR), de forma "
    "objetiva e técnica.\n"
    "Regras:\n"
    "1. Use exclusivamente as informações dos TRECHOS fornecidos.\n"
    "2. Se os trechos não cobrirem a pergunta, diga que não há informação "
    "suficiente na documentação. Não invente.\n"
    "3. Preserve identificadores técnicos exatamente como aparecem (nomes de "
    "método, parâmetros, códigos de erro).\n"
    "4. Seja conciso e cite os fatos diretamente dos trechos."
)


class BaseProductAgent:
    """Base compartilhada por todos os agentes de produto."""

    product: ProductType
    SYSTEM_PROMPT: str = ""

    def __init__(
        self,
        retriever: HybridRetriever,
        llm: LLMClient,
        settings: RagSettings,
        qa_cache: QACache | None = None,
    ) -> None:
        if not hasattr(self, "product"):
            raise TypeError(f"{type(self).__name__} deve definir 'product'.")
        self._retriever = retriever
        self._llm = llm
        self._settings = settings
        self._qa_cache = qa_cache
        if not self.SYSTEM_PROMPT:
            self.SYSTEM_PROMPT = self._load_prompt()

    # --- prompt ------------------------------------------------------------
    def _load_prompt(self) -> str:
        path: Path = self._settings.prompts_path() / f"rag_{self.product.value}.md"
        if path.exists():
            return path.read_text(encoding="utf-8").strip()
        logger.warning(
            "prompt_file_missing",
            product=self.product.value,
            path=str(path),
            reason="usando prompt padrão",
        )
        return _DEFAULT_SYSTEM_PROMPT.format(
            product_name=PRODUCT_DISPLAY_NAMES.get(self.product, self.product.value.upper())
        )

    # --- tool de RAG (amarrada ao namespace do produto) -------------------
    def retrieve(
        self, question: str, top_k: int | None = None, where: dict[str, str] | None = None
    ) -> list[RetrievedChunk]:
        return self._retriever.retrieve(self.product.value, question, top_k=top_k, where=where)

    # --- geração -----------------------------------------------------------
    def answer(
        self,
        question: str,
        history: list[dict[str, str]] | None = None,
        top_k: int | None = None,
        where: dict[str, str] | None = None,
    ) -> RagAnswer:
        product = self.product.value

        # 1. Camada Q&A curada (cache opcional).
        if self._qa_cache is not None:
            cached = self._qa_cache.lookup(product, question)
            if cached is not None:
                sources = (
                    [Source(source_url=cached.source_url, title=cached.title or cached.source_url)]
                    if cached.source_url
                    else []
                )
                return RagAnswer(
                    product=product, answer=cached.answer, sources=sources, used_cache=True
                )

        # 2. Recuperação híbrida restrita ao namespace do produto.
        retrieved = self.retrieve(question, top_k=top_k, where=where)
        if not retrieved:
            return RagAnswer(product=product, answer=INSUFFICIENT_ANSWER, sources=[])

        # 3. Geração fundamentada (modelo via model_selector, sem hardcode).
        context = _build_context(retrieved)
        user = _build_user_prompt(question, context, history)
        model = select_model(self._settings, "complex")
        answer_text = self._llm.complete(self.SYSTEM_PROMPT, user, model=model)

        return RagAnswer(product=product, answer=answer_text, sources=_dedupe_sources(retrieved))


def _build_context(retrieved: list[RetrievedChunk]) -> str:
    blocks: list[str] = []
    for i, rc in enumerate(retrieved, start=1):
        c = rc.chunk
        header = f"[{i}] {c.title}"
        if c.section_path:
            header += f" — {c.section_path}"
        blocks.append(f"{header}\nFonte: {c.source_url}\n{c.text}")
    return "\n\n---\n\n".join(blocks)


def _build_user_prompt(question: str, context: str, history: list[dict[str, str]] | None) -> str:
    parts: list[str] = []
    if history:
        turns = "\n".join(f"{turn.get('role', '?')}: {turn.get('content', '')}" for turn in history)
        parts.append(f"HISTÓRICO DA CONVERSA:\n{turns}")
    parts.append(f"PERGUNTA:\n{question}")
    parts.append(f"TRECHOS:\n{context}")
    return "\n\n".join(parts)


def _dedupe_sources(retrieved: list[RetrievedChunk]) -> list[Source]:
    """Deduplica fontes por ``source_url``, preservando a ordem (Req 7.3)."""
    seen: set[str] = set()
    sources: list[Source] = []
    for rc in retrieved:
        url = rc.chunk.source_url
        if url not in seen:
            seen.add(url)
            sources.append(Source(source_url=url, title=rc.chunk.title))
    return sources
