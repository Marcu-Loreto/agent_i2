"""Logging estruturado (JSON) para ingestão, indexação, consulta e avaliação.

Usa ``structlog`` quando disponível; caso contrário, recai para um logger
mínimo baseado na stdlib que emite JSON. Nunca registre segredos (Req 11.3):
logue apenas nomes/flags, jamais valores de chaves de API.
"""

from __future__ import annotations

import json
import logging
import sys
from typing import Any

try:  # pragma: no cover - caminho dependente de ambiente
    import structlog

    _HAS_STRUCTLOG = True
except ImportError:  # pragma: no cover
    _HAS_STRUCTLOG = False


_CONFIGURED = False


def _configure() -> None:
    global _CONFIGURED
    if _CONFIGURED:
        return
    if _HAS_STRUCTLOG:
        structlog.configure(
            processors=[
                structlog.processors.add_log_level,
                structlog.processors.TimeStamper(fmt="iso"),
                structlog.processors.JSONRenderer(),
            ],
            logger_factory=structlog.PrintLoggerFactory(file=sys.stderr),
            cache_logger_on_first_use=True,
        )
    else:
        logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(message)s")
    _CONFIGURED = True


class _StdlibLogger:
    """Adaptador mínimo com a mesma assinatura por palavras-chave do structlog."""

    def __init__(self, name: str) -> None:
        self._log = logging.getLogger(name)

    def _emit(self, level: int, event: str, **kwargs: Any) -> None:
        payload = {"event": event, **kwargs}
        self._log.log(level, json.dumps(payload, ensure_ascii=False, default=str))

    def debug(self, event: str, **kwargs: Any) -> None:
        self._emit(logging.DEBUG, event, **kwargs)

    def info(self, event: str, **kwargs: Any) -> None:
        self._emit(logging.INFO, event, **kwargs)

    def warning(self, event: str, **kwargs: Any) -> None:
        self._emit(logging.WARNING, event, **kwargs)

    def error(self, event: str, **kwargs: Any) -> None:
        self._emit(logging.ERROR, event, **kwargs)


def get_logger(name: str) -> Any:
    """Retorna um logger estruturado (structlog ou fallback stdlib)."""
    _configure()
    if _HAS_STRUCTLOG:
        return structlog.get_logger(name)
    return _StdlibLogger(name)
