"""Chunking por cabeçalho Markdown com ids determinísticos (Req 2).

Estratégia:
1. Divide o corpo por cabeçalhos (``#``, ``##``, ``###``), montando o
   ``section_path`` a partir da hierarquia de títulos.
2. Cada seção que excede ``chunk_max_tokens`` é subdividida com ``chunk_overlap``,
   evitando quebrar blocos de código cercados por ``` quando possível.
3. Cada chunk recebe id ``sha256(product + doc_path + section_path + texto)``,
   garantindo reindexação idempotente.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

from src.rag.models import Chunk, Document

_HEADING_RE = re.compile(r"^(#{1,3})\s+(.*\S)\s*#*\s*$")
_FENCE_RE = re.compile(r"^\s*(```|~~~)")


@dataclass
class _Section:
    section_path: str
    lines: list[str]


def estimate_tokens(text: str) -> int:
    """Estimativa leve de tokens (~palavras + pontuação), sem dependências."""
    return len(re.findall(r"\w+|[^\w\s]", text))


def _clean_heading(text: str) -> str:
    # Remove âncoras do tipo "[¶](#... )" presentes na doc CPQD.
    text = re.sub(r"\[¶\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return text.strip()


def _split_by_headings(body: str) -> list[_Section]:
    """Divide o corpo em seções pela hierarquia de cabeçalhos h1-h3."""
    sections: list[_Section] = []
    heading_stack: list[tuple[int, str]] = []  # (nível, texto)
    current_lines: list[str] = []
    in_fence = False

    def current_path() -> str:
        return " > ".join(text for _, text in heading_stack)

    def flush() -> None:
        if any(line.strip() for line in current_lines):
            sections.append(_Section(section_path=current_path(), lines=current_lines.copy()))
        current_lines.clear()

    for line in body.splitlines():
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            current_lines.append(line)
            continue

        match = None if in_fence else _HEADING_RE.match(line)
        if match:
            flush()
            level = len(match.group(1))
            heading_text = _clean_heading(match.group(2))
            # Remove níveis iguais ou mais profundos antes de empilhar.
            while heading_stack and heading_stack[-1][0] >= level:
                heading_stack.pop()
            heading_stack.append((level, heading_text))
        else:
            current_lines.append(line)

    flush()
    return sections


def _split_oversized(text: str, max_tokens: int, overlap: int) -> list[str]:
    """Subdivide por tamanho preservando blocos de código quando possível."""
    if estimate_tokens(text) <= max_tokens:
        return [text]

    # Quebra em blocos atômicos (parágrafos e blocos de código inteiros).
    blocks: list[str] = []
    buffer: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            buffer.append(line)
            continue
        if not in_fence and not line.strip():
            if buffer:
                blocks.append("\n".join(buffer))
                buffer = []
        else:
            buffer.append(line)
    if buffer:
        blocks.append("\n".join(buffer))

    chunks: list[str] = []
    current: list[str] = []
    current_tokens = 0
    for block in blocks:
        block_tokens = estimate_tokens(block)
        if current and current_tokens + block_tokens > max_tokens:
            chunks.append("\n\n".join(current))
            current = _overlap_tail(current, overlap)
            current_tokens = sum(estimate_tokens(b) for b in current)
        current.append(block)
        current_tokens += block_tokens
    if current:
        chunks.append("\n\n".join(current))
    return chunks


def _overlap_tail(blocks: list[str], overlap_tokens: int) -> list[str]:
    """Mantém os últimos blocos até ~``overlap_tokens`` para dar contexto."""
    if overlap_tokens <= 0:
        return []
    tail: list[str] = []
    total = 0
    for block in reversed(blocks):
        tail.insert(0, block)
        total += estimate_tokens(block)
        if total >= overlap_tokens:
            break
    return tail


def chunk_id(product: str, doc_path: str, section_path: str, text: str) -> str:
    """Id determinístico para upsert idempotente (Req 2.5)."""
    payload = f"{product}\x00{doc_path}\x00{section_path}\x00{text}".encode()
    return hashlib.sha256(payload).hexdigest()


def chunk_document(doc: Document, max_tokens: int, overlap: int) -> list[Chunk]:
    """Converte um ``Document`` em uma lista de ``Chunk`` com metadados."""
    chunks: list[Chunk] = []
    for section in _split_by_headings(doc.body):
        section_text = "\n".join(section.lines).strip()
        if not section_text:
            continue
        for piece in _split_oversized(section_text, max_tokens, overlap):
            piece = piece.strip()
            if not piece:
                continue
            cid = chunk_id(doc.product, doc.doc_path, section.section_path, piece)
            chunks.append(
                Chunk(
                    id=cid,
                    product=doc.product,
                    text=piece,
                    source_url=doc.source_url,
                    title=doc.title,
                    section_path=section.section_path,
                    doc_path=doc.doc_path,
                )
            )
    return chunks
