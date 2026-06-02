"""Carregamento de documentos Markdown e parsing de front-matter (Req 1).

Lê recursivamente todos os ``.md`` do diretório de um produto, separa o
front-matter YAML simples (``source_url``, ``title``) do corpo e produz
``Document``. Quando o front-matter falta ou é inválido, registra aviso e usa o
caminho relativo do arquivo como ``source_url`` de fallback (Req 1.3).
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

from src.rag.logging import get_logger
from src.rag.models import Document

logger = get_logger(__name__)

_FRONT_MATTER_DELIM = "---"


@dataclass
class LoadReport:
    """Contagem de arquivos lidos, ignorados e com erro (Req 1.4)."""

    product: str
    read: int = 0
    skipped: int = 0
    errors: int = 0
    missing_front_matter: int = 0
    error_paths: list[str] = field(default_factory=list)


def _parse_front_matter(raw: str) -> tuple[dict[str, str], str]:
    """Separa o front-matter (entre ``---``) do corpo.

    Parser intencionalmente simples (formato ``key: "value"``) para evitar uma
    dependência de YAML. Retorna ``({}, raw)`` quando não há front-matter válido.
    """
    if not raw.startswith(_FRONT_MATTER_DELIM):
        return {}, raw

    lines = raw.splitlines()
    # Procura o delimitador de fechamento.
    end_idx: int | None = None
    for i in range(1, len(lines)):
        if lines[i].strip() == _FRONT_MATTER_DELIM:
            end_idx = i
            break
    if end_idx is None:
        return {}, raw

    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if not line.strip() or ":" not in line:
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip('"').strip("'")

    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


def load_document(product: str, md_path: Path, base_dir: Path) -> Document:
    """Carrega um único ``.md`` como ``Document``."""
    raw = md_path.read_text(encoding="utf-8")
    meta, body = _parse_front_matter(raw)
    doc_path = str(md_path.relative_to(base_dir))

    source_url = meta.get("source_url", "").strip()
    title = meta.get("title", "").strip()

    if not source_url:
        logger.warning(
            "front_matter_missing",
            product=product,
            doc_path=doc_path,
            reason="source_url ausente; usando doc_path como fallback",
        )
        source_url = doc_path
    if not title:
        # Usa o primeiro cabeçalho do corpo ou o nome do arquivo como título.
        title = _first_heading(body) or md_path.stem

    return Document(
        product=product,
        doc_path=doc_path,
        source_url=source_url,
        title=title,
        body=body,
    )


def _first_heading(body: str) -> str:
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip()
    return ""


def load_product_docs(product: str, source_dir: Path) -> tuple[list[Document], LoadReport]:
    """Lê recursivamente todos os ``.md`` de um produto (Req 1.1)."""
    report = LoadReport(product=product)
    docs: list[Document] = []

    if not source_dir.exists():
        logger.error("source_dir_missing", product=product, path=str(source_dir))
        report.errors += 1
        return docs, report

    for md_path in iter_markdown_files(source_dir):
        try:
            doc = load_document(product, md_path, source_dir)
            if not doc.body.strip():
                report.skipped += 1
                continue
            docs.append(doc)
            report.read += 1
            if doc.source_url == doc.doc_path:
                report.missing_front_matter += 1
        except Exception as exc:  # noqa: BLE001 - registra e segue
            report.errors += 1
            report.error_paths.append(str(md_path))
            logger.error("load_error", product=product, path=str(md_path), error=str(exc))

    logger.info(
        "load_complete",
        product=product,
        read=report.read,
        skipped=report.skipped,
        errors=report.errors,
        missing_front_matter=report.missing_front_matter,
    )
    return docs, report


def iter_markdown_files(source_dir: Path) -> Iterator[Path]:
    """Itera, de forma ordenada e determinística, sobre os ``.md`` do diretório."""
    yield from sorted(source_dir.rglob("*.md"))
