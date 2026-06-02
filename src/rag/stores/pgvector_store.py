"""Vector store de produção via Postgres + pgvector (Req 4.3).

Usa uma única tabela ``rag_chunks`` com coluna ``product`` para isolar os
namespaces lógicos. ``psycopg`` e ``pgvector`` são importados de forma preguiçosa.
"""

from __future__ import annotations

from src.rag.models import Chunk, RetrievedChunk

_DDL = """
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS rag_chunks (
    id           TEXT PRIMARY KEY,
    product      TEXT NOT NULL,
    text         TEXT NOT NULL,
    source_url   TEXT NOT NULL,
    title        TEXT NOT NULL,
    section_path TEXT NOT NULL DEFAULT '',
    doc_path     TEXT NOT NULL DEFAULT '',
    embedding    vector
);
CREATE INDEX IF NOT EXISTS rag_chunks_product_idx ON rag_chunks (product);
"""


class PgVectorStore:
    def __init__(self, database_url: str) -> None:
        import psycopg
        from pgvector.psycopg import register_vector

        self._psycopg = psycopg
        self._register_vector = register_vector
        self._dsn = database_url
        with self._connect() as conn:
            conn.execute(_DDL)
            conn.commit()

    def _connect(self):  # noqa: ANN202 - conexão psycopg
        conn = self._psycopg.connect(self._dsn)
        self._register_vector(conn)
        return conn

    def upsert(self, product: str, chunks: list[Chunk], vectors: list[list[float]]) -> None:
        if not chunks:
            return
        with self._connect() as conn:
            with conn.cursor() as cur:
                for chunk, vec in zip(chunks, vectors, strict=True):
                    cur.execute(
                        """
                        INSERT INTO rag_chunks
                            (id, product, text, source_url, title, section_path, doc_path, embedding)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (id) DO UPDATE SET
                            text = EXCLUDED.text,
                            source_url = EXCLUDED.source_url,
                            title = EXCLUDED.title,
                            section_path = EXCLUDED.section_path,
                            doc_path = EXCLUDED.doc_path,
                            embedding = EXCLUDED.embedding
                        """,
                        (
                            chunk.id,
                            product,
                            chunk.text,
                            chunk.source_url,
                            chunk.title,
                            chunk.section_path,
                            chunk.doc_path,
                            vec,
                        ),
                    )
            conn.commit()

    def query(
        self,
        product: str,
        vector: list[float],
        top_k: int,
        where: dict[str, str] | None = None,
    ) -> list[RetrievedChunk]:
        clauses = ["product = %s"]
        params: list[object] = [product]
        if where:
            for key, value in where.items():
                if key == "section_path":
                    clauses.append("section_path LIKE %s")
                    params.append(f"{value}%")
                else:
                    clauses.append(f"{key} = %s")
                    params.append(value)
        where_sql = " AND ".join(clauses)
        sql = f"""
            SELECT id, product, text, source_url, title, section_path, doc_path,
                   1 - (embedding <=> %s::vector) AS score
            FROM rag_chunks
            WHERE {where_sql}
            ORDER BY embedding <=> %s::vector
            LIMIT %s
        """
        with self._connect() as conn, conn.cursor() as cur:
            cur.execute(sql, [vector, *params, vector, top_k])
            rows = cur.fetchall()
        results: list[RetrievedChunk] = []
        for row in rows:
            chunk = Chunk(
                id=row[0],
                product=row[1],
                text=row[2],
                source_url=row[3],
                title=row[4],
                section_path=row[5],
                doc_path=row[6],
            )
            results.append(RetrievedChunk(chunk=chunk, score=float(row[7])))
        return results

    def delete_missing(self, product: str, keep_ids: set[str]) -> int:
        with self._connect() as conn, conn.cursor() as cur:
            if keep_ids:
                cur.execute(
                    "DELETE FROM rag_chunks WHERE product = %s AND NOT (id = ANY(%s))",
                    (product, list(keep_ids)),
                )
            else:
                cur.execute("DELETE FROM rag_chunks WHERE product = %s", (product,))
            removed = cur.rowcount
            conn.commit()
        return int(removed)

    def all_chunks(self, product: str) -> list[Chunk]:
        with self._connect() as conn, conn.cursor() as cur:
            cur.execute(
                """SELECT id, product, text, source_url, title, section_path, doc_path
                   FROM rag_chunks WHERE product = %s""",
                (product,),
            )
            rows = cur.fetchall()
        return [
            Chunk(
                id=r[0],
                product=r[1],
                text=r[2],
                source_url=r[3],
                title=r[4],
                section_path=r[5],
                doc_path=r[6],
            )
            for r in rows
        ]
