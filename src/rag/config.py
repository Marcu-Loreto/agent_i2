"""Configuração do RAG via variáveis de ambiente (Req 10).

Todas as variáveis usam o prefixo ``RAG_`` (exceto chaves de provedores como
``OPENAI_API_KEY``). Há padrões sensatos para desenvolvimento, de modo que o
sistema rode localmente sem serviços externos além da API de embeddings.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Produtos suportados — cada um possui um RAG isolado.
PRODUCTS: tuple[str, ...] = ("asr", "bio", "trd", "tts")


class RagSettings(BaseSettings):
    """Configurações do pipeline e do serviço de consulta do RAG."""

    # --- Origem do corpus (produto -> diretório) ---------------------------
    # No design os documentos viviam em ``crawl_output/``; neste workspace o
    # corpus já coletado está em ``RAG/``. Tudo é sobrescrevível por env
    # (RAG_SOURCE_DIRS como JSON) sem caminhos absolutos hardcoded.
    source_dirs: dict[str, str] = Field(
        default_factory=lambda: {
            "trd": "RAG/cpqd_trd_3.13.0",
            "bio": "RAG/cpqd_bio_latest",
            "asr": "RAG/cpqd_asr_latest",
            "tts": "RAG/cpqd_tts_latest",
        }
    )

    # --- Backend vetorial --------------------------------------------------
    # local  -> arquivo (numpy), sem dependências pesadas (dev padrão)
    # chroma -> chromadb persistente (opcional)
    # pgvector -> Postgres + pgvector (produção)
    vector_backend: str = "local"
    vector_path: str = ".rag_index"
    database_url: str | None = None

    # --- Embeddings --------------------------------------------------------
    embedding_provider: str = "openai"  # openai | hf | fake
    embedding_model: str = "text-embedding-3-large"
    embedding_batch_size: int = 64
    fake_embedding_dim: int = 256  # usado por provider=fake (testes/offline)

    # --- Chunking ----------------------------------------------------------
    chunk_max_tokens: int = 800
    chunk_overlap: int = 120

    # --- Recuperação híbrida ----------------------------------------------
    top_k: int = 6
    rrf_k: int = 60
    weight_vector: float = 1.0
    weight_lexical: float = 1.0
    relevance_threshold: float = 0.2  # similaridade mínima (cosseno) p/ ser relevante

    # --- Camada Q&A curada (opcional) -------------------------------------
    qa_cache_enabled: bool = False
    qa_cache_threshold: float = 0.92

    # --- LLM de geração e seleção de modelo --------------------------------
    # Estratégia de seleção: auto | simple | complex (Req 12.4).
    model_strategy: str = "auto"
    llm_model_simple: str = "gpt-4o-mini"  # tarefas simples (ex.: classificação)
    llm_model_complex: str = "gpt-4o"  # tarefas complexas (ex.: geração)
    llm_model: str = "gpt-4o-mini"  # fallback genérico
    llm_temperature: float = 0.1
    llm_max_tokens: int = 1024

    # --- Camada de agentes / roteamento -----------------------------------
    prompts_dir: str = "packages/prompts"
    route_confidence_threshold: float = 0.5  # limiar do supervisor (Req 13.3)

    # --- Chaves de provedores (sem prefixo RAG_) --------------------------
    openai_api_key: str | None = Field(
        default=None,
        validation_alias=AliasChoices("OPENAI_API_KEY", "RAG_OPENAI_API_KEY"),
    )
    openai_base_url: str | None = Field(
        default=None,
        validation_alias=AliasChoices("OPENAI_BASE_URL", "RAG_OPENAI_BASE_URL"),
    )

    model_config = SettingsConfigDict(
        env_prefix="RAG_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- Helpers -----------------------------------------------------------
    def resolve_source_dir(self, product: str) -> Path:
        """Retorna o diretório de origem de um produto como ``Path``."""
        if product not in self.source_dirs:
            raise KeyError(
                f"produto '{product}' não configurado em RAG_SOURCE_DIRS "
                f"(disponíveis: {sorted(self.source_dirs)})"
            )
        return Path(self.source_dirs[product]).expanduser()

    def index_path(self) -> Path:
        """Diretório onde os índices locais e metadados são persistidos."""
        return Path(self.vector_path).expanduser()

    def prompts_path(self) -> Path:
        """Diretório dos prompts de sistema dos agentes."""
        return Path(self.prompts_dir).expanduser()


@lru_cache
def get_settings() -> RagSettings:
    """Singleton em cache das configurações (padrão do projeto)."""
    return RagSettings()
