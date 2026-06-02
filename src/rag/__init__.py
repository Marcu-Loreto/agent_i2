"""RAG multi-produto (ASR, BIO, TRD, TTS).

Cada produto possui um índice vetorial isolado (namespace/coleção própria) e um
agente que responde, em pt-BR, apenas com base nos trechos recuperados do seu
próprio corpo de documentação.
"""

__all__ = ["__version__"]

__version__ = "0.1.0"
