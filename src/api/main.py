"""Aplicação FastAPI que expõe o RAG multi-produto (Req 15).

Monta as rotas versionadas sob ``/api/v1``. Execução:
    uvicorn src.api.main:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI

from src.api.v1.routes import rag

app = FastAPI(title="RAG Multi-Produto CPQD", version="0.1.0")
app.include_router(rag.router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
