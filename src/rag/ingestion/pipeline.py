"""Pipeline de ingestão por produto (Req 1, 4, 8, 11).

Orquestra: loader -> chunker -> embedder -> vector store -> BM25. Gera relatório
(lidos, chunks, falhas) e registra metadados de indexação por coleção.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from src.rag.config import RagSettings
from src.rag.ingestion.chunker import chunk_document
from src.rag.ingestion.embedder import Embedder
from src.rag.ingestion.loader import load_product_docs
from src.rag.logging import get_logger
from src.rag.models import Chunk
from src.rag.stores.base import VectorStore
from src.rag.stores.bm25_index import BM25Index

logger = get_logger(__name__)


@dataclass
class IngestReport:
    product: str
    docs_read: int = 0
    chunks_indexed: int = 0
    embedding_failures: int = 0
    removed_obsolete: int = 0
    failed_chunk_ids: list[str] = field(default_factory=list)


class IngestionPipeline:
    def __init__(
        self,
        settings: RagSettings,
        embedder: Embedder,
        vector_store: VectorStore,
        bm25: BM25Index,
    ) -> None:
        self._settings = settings
        self._embedder = embedder
        self._vector = vector_store
        self._bm25 = bm25

    def ingest_product(self, product: str, rebuild: bool = False) -> IngestReport:
        s = self._settings
        report = IngestReport(product=product)
        source_dir = s.resolve_source_dir(product)
        logger.info("ingest_start", product=product, source_dir=str(source_dir), rebuild=rebuild)

        docs, _ = load_product_docs(product, source_dir)
        report.docs_read = len(docs)

        all_chunks: list[Chunk] = []
        for doc in docs:
            all_chunks.extend(chunk_document(doc, s.chunk_max_tokens, s.chunk_overlap))

        if rebuild:
            # Remove tudo antes de reindexar do zero.
            self._vector.delete_missing(product, keep_ids=set())

        # Embeddings (tolerante a falhas por chunk).
        indexed_chunks, vectors, failed = self._embed_chunks(all_chunks)
        report.embedding_failures = len(failed)
        report.failed_chunk_ids = [c.id for c in failed]

        if indexed_chunks:
            self._vector.upsert(product, indexed_chunks, vectors)
            self._bm25.build(product, indexed_chunks)
        report.chunks_indexed = len(indexed_chunks)

        # Remove obsoletos (idempotência na reindexação).
        keep_ids = {c.id for c in indexed_chunks}
        report.removed_obsolete = self._vector.delete_missing(product, keep_ids)

        self._write_index_meta(product, report)
        logger.info(
            "ingest_complete",
            product=product,
            docs_read=report.docs_read,
            chunks_indexed=report.chunks_indexed,
            embedding_failures=report.embedding_failures,
            removed_obsolete=report.removed_obsolete,
        )
        return report

    def _embed_chunks(
        self, chunks: list[Chunk]
    ) -> tuple[list[Chunk], list[list[float]], list[Chunk]]:
        if not chunks:
            return [], [], []
        try:
            vectors = self._embedder.embed([c.text for c in chunks])
            return chunks, vectors, []
        except Exception as exc:  # noqa: BLE001 - degrada para chunk a chunk
            logger.warning("batch_embed_failed", error=str(exc))

        ok_chunks: list[Chunk] = []
        ok_vectors: list[list[float]] = []
        failed: list[Chunk] = []
        for chunk in chunks:
            try:
                vec = self._embedder.embed([chunk.text])[0]
                ok_chunks.append(chunk)
                ok_vectors.append(vec)
            except Exception as exc:  # noqa: BLE001 - registra e segue
                failed.append(chunk)
                logger.error("embed_failed", chunk_id=chunk.id, error=str(exc))
        return ok_chunks, ok_vectors, failed

    def _write_index_meta(self, product: str, report: IngestReport) -> None:
        meta_path = self._settings.index_path() / "index_meta.json"
        meta_path.parent.mkdir(parents=True, exist_ok=True)
        data: dict[str, object] = {}
        if meta_path.exists():
            data = json.loads(meta_path.read_text(encoding="utf-8"))
        data[product] = {
            "indexed_at": datetime.now(timezone.utc).isoformat(),
            "embedding_provider": self._settings.embedding_provider,
            "embedding_model": self._settings.embedding_model,
            "chunk_count": report.chunks_indexed,
            "docs_read": report.docs_read,
            "report": asdict(report),
        }
        meta_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
