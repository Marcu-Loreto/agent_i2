"""Testes do chunker: ids determinísticos, metadados e tamanho (Req 2)."""

from __future__ import annotations

from src.rag.ingestion.chunker import chunk_document, chunk_id, estimate_tokens
from src.rag.models import Document


def _doc(body: str) -> Document:
    return Document(
        product="asr",
        doc_path="api_rest/methods.md",
        source_url="https://x/methods.html",
        title="Métodos",
        body=body,
    )


def test_deterministic_id() -> None:
    a = chunk_id("asr", "doc.md", "Seção", "texto")
    b = chunk_id("asr", "doc.md", "Seção", "texto")
    c = chunk_id("asr", "doc.md", "Outra", "texto")
    assert a == b
    assert a != c


def test_same_content_same_chunks() -> None:
    body = "# Título\nConteúdo da seção um.\n\n## Sub\nConteúdo da sub."
    first = chunk_document(_doc(body), max_tokens=800, overlap=120)
    second = chunk_document(_doc(body), max_tokens=800, overlap=120)
    assert [c.id for c in first] == [c.id for c in second]


def test_metadata_present_in_all_chunks() -> None:
    body = "# A\ntexto a\n\n## B\ntexto b\n\n### C\ntexto c"
    chunks = chunk_document(_doc(body), max_tokens=800, overlap=120)
    assert chunks
    for c in chunks:
        assert c.product == "asr"
        assert c.source_url == "https://x/methods.html"
        assert c.title == "Métodos"
        assert c.doc_path == "api_rest/methods.md"
        assert c.id


def test_section_path_hierarchy() -> None:
    body = "# API REST\nintro\n\n## methods\nm\n\n### RestSynthesize\nrs"
    chunks = chunk_document(_doc(body), max_tokens=800, overlap=120)
    paths = {c.section_path for c in chunks}
    assert "API REST > methods > RestSynthesize" in paths


def test_oversized_section_is_split() -> None:
    big = "\n\n".join(f"Parágrafo número {i} com algum conteúdo extra." for i in range(60))
    body = f"# Grande\n{big}"
    chunks = chunk_document(_doc(body), max_tokens=50, overlap=10)
    assert len(chunks) > 1
    for c in chunks:
        assert estimate_tokens(c.text) <= 50 * 3  # margem por blocos atômicos
