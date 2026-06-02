"""Modelos de domínio do RAG (Pydantic v2)."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Chunk(BaseModel):
    """Trecho indexável de um documento, com metadados de origem."""

    id: str  # sha256 determinístico (produto + doc_path + section_path + texto)
    product: str
    text: str
    source_url: str
    title: str
    section_path: str = ""  # ex.: "api_rest > methods > RestSynthesize"
    doc_path: str = ""  # caminho relativo do .md de origem

    def metadata(self) -> dict[str, str]:
        """Metadados serializáveis (para vector stores que aceitam dict)."""
        return {
            "product": self.product,
            "source_url": self.source_url,
            "title": self.title,
            "section_path": self.section_path,
            "doc_path": self.doc_path,
        }


class Source(BaseModel):
    """Fonte citável de uma resposta."""

    source_url: str
    title: str


class RetrievedChunk(BaseModel):
    """Chunk recuperado com seu score de relevância fundido."""

    chunk: Chunk
    score: float


class RagAnswer(BaseModel):
    """Resposta final de um agente, em pt-BR, com fontes deduplicadas."""

    product: str
    answer: str
    sources: list[Source] = Field(default_factory=list)
    used_cache: bool = False


class Document(BaseModel):
    """Documento Markdown carregado, já com front-matter separado do corpo."""

    product: str
    doc_path: str
    source_url: str
    title: str
    body: str
