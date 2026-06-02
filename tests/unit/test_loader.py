"""Testes do loader e parsing de front-matter (Req 1.2, 1.3)."""

from __future__ import annotations

from pathlib import Path

from src.rag.ingestion.loader import _parse_front_matter, load_product_docs


def test_front_matter_present() -> None:
    raw = '---\nsource_url: "https://x/y.html"\ntitle: "Título"\n---\n# Corpo\ntexto'
    meta, body = _parse_front_matter(raw)
    assert meta["source_url"] == "https://x/y.html"
    assert meta["title"] == "Título"
    assert body.startswith("# Corpo")


def test_front_matter_absent() -> None:
    raw = "# Sem front-matter\nconteúdo"
    meta, body = _parse_front_matter(raw)
    assert meta == {}
    assert body == raw


def test_front_matter_malformed_unterminated() -> None:
    raw = '---\nsource_url: "https://x"\n# nunca fecha'
    meta, body = _parse_front_matter(raw)
    assert meta == {}
    assert body == raw


def test_load_product_docs_fallback_source_url(tmp_path: Path) -> None:
    product_dir = tmp_path / "asr"
    product_dir.mkdir()
    # Documento sem front-matter -> usa doc_path como source_url.
    (product_dir / "no_fm.md").write_text("# Olá\ncorpo", encoding="utf-8")
    # Documento com front-matter completo.
    (product_dir / "with_fm.md").write_text(
        '---\nsource_url: "https://x/a.html"\ntitle: "A"\n---\n# A\ncorpo',
        encoding="utf-8",
    )
    docs, report = load_product_docs("asr", product_dir)
    assert report.read == 2
    by_path = {d.doc_path: d for d in docs}
    assert by_path["no_fm.md"].source_url == "no_fm.md"
    assert by_path["with_fm.md"].source_url == "https://x/a.html"
    assert report.missing_front_matter == 1


def test_load_missing_dir() -> None:
    docs, report = load_product_docs("asr", Path("/does/not/exist"))
    assert docs == []
    assert report.errors == 1
