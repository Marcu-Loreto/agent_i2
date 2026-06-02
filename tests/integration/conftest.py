"""Fixtures de integração: corpus sintético + índice ingerido (sem rede).

Constrói um pequeno corpus Markdown (um conjunto de páginas por produto) em
``tmp_path`` e executa o pipeline real de ingestão usando o backend local e o
``FakeEmbedder`` determinístico. Assim os testes de integração exercitam o
caminho ponta a ponta (loader → chunker → embedder → vector store → BM25) sem
qualquer dependência externa.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from src.rag.config import PRODUCTS, RagSettings
from src.rag.factory import build_pipeline

# produto -> [(caminho_relativo, source_url, title, corpo)]
_CORPUS: dict[str, list[tuple[str, str, str, str]]] = {
    "asr": [
        (
            "index.md",
            "https://docs.example.com/asr/index.html",
            "ASR — Visão Geral",
            "# ASR\n\nO ASR realiza reconhecimento automático de fala em português.",
        ),
        (
            "config_asr/recog.md",
            "https://docs.example.com/asr/recog.html",
            "ASR — Configuração de Reconhecimento",
            "# Configuração\n\nO parâmetro session_timeout controla o tempo limite "
            "da sessão de reconhecimento de fala.",
        ),
    ],
    "bio": [
        (
            "index.md",
            "https://docs.example.com/bio/index.html",
            "BIO — Visão Geral",
            "# BIO\n\nA biometria de voz realiza verificação e identificação de locutor.",
        ),
    ],
    "trd": [
        (
            "index.md",
            "https://docs.example.com/trd/index.html",
            "TRD — Visão Geral",
            "# TRD\n\nA transcrição de diálogos converte o áudio de conversas em texto.",
        ),
    ],
    "tts": [
        (
            "index.md",
            "https://docs.example.com/tts/index.html",
            "TTS — Visão Geral",
            "# TTS\n\nA síntese de fala converte texto em áudio, com suporte a SSML "
            "através do método RestSynthesizeSSML.",
        ),
    ],
}


def _write_corpus(root: Path) -> dict[str, str]:
    """Escreve o corpus sintético em disco e retorna o mapa produto -> diretório."""
    source_dirs: dict[str, str] = {}
    for product, docs in _CORPUS.items():
        product_dir = root / product
        for rel, url, title, body in docs:
            path = product_dir / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            front_matter = f'---\nsource_url: "{url}"\ntitle: "{title}"\n---\n'
            path.write_text(front_matter + body, encoding="utf-8")
        source_dirs[product] = str(product_dir)
    return source_dirs


@pytest.fixture
def integration_settings(tmp_path: Path) -> RagSettings:
    """Settings isoladas apontando para o corpus sintético (fake embeddings)."""
    source_dirs = _write_corpus(tmp_path / "corpus")
    return RagSettings(
        source_dirs=source_dirs,
        vector_backend="local",
        vector_path=str(tmp_path / "index"),
        embedding_provider="fake",
        fake_embedding_dim=128,
        chunk_max_tokens=200,
        chunk_overlap=20,
        relevance_threshold=0.0,
        prompts_dir="packages/prompts",
    )


@pytest.fixture
def ingested_settings(integration_settings: RagSettings) -> RagSettings:
    """Indexa todos os produtos do corpus sintético e devolve as settings."""
    pipeline = build_pipeline(integration_settings)
    for product in PRODUCTS:
        pipeline.ingest_product(product, rebuild=True)
    return integration_settings
