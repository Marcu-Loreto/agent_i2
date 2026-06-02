"""Conveniência: expõe o app FastAPI na raiz.

Permite rodar tanto ``uvicorn app:app`` quanto ``uvicorn src.api.main:app``.
"""

from __future__ import annotations

from dotenv import load_dotenv

load_dotenv()

from src.api.main import app  # noqa: E402

__all__ = ["app"]
