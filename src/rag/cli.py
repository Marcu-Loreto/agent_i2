"""CLI do RAG multi-produto (Req 8, 10, 11).

Comandos:
    python -m src.rag.cli ingest --product asr [--rebuild]
    python -m src.rag.cli ingest --all
    python -m src.rag.cli query --product tts "como sintetizar via REST com SSML?"
    python -m src.rag.cli evaluate --product asr
    python -m src.rag.cli reindex --product asr   # alias de ingest --rebuild
"""

from __future__ import annotations

import argparse
import sys

from src.rag.config import PRODUCTS, RagSettings, get_settings
from src.rag.factory import build_agent, build_pipeline, build_retriever
from src.rag.logging import get_logger

logger = get_logger(__name__)


def _validate_settings(settings: RagSettings, *, needs_llm: bool) -> None:
    """Falha rápida com mensagem clara quando faltar config obrigatória (Req 10.5)."""
    provider = settings.embedding_provider.lower()
    if provider == "openai" and not settings.openai_api_key:
        _fail("OPENAI_API_KEY não configurada (necessária para embeddings 'openai').")
    if settings.vector_backend.lower() == "pgvector" and not settings.database_url:
        _fail("DATABASE_URL não configurada (necessária para RAG_VECTOR_BACKEND=pgvector).")
    if needs_llm and provider != "fake" and not settings.openai_api_key:
        _fail("OPENAI_API_KEY não configurada (necessária para gerar respostas).")


def _fail(message: str) -> None:
    logger.error("config_error", message=message)
    print(f"Erro de configuração: {message}", file=sys.stderr)
    raise SystemExit(2)


def _resolve_products(args: argparse.Namespace) -> list[str]:
    if getattr(args, "all", False):
        return list(PRODUCTS)
    if not args.product:
        _fail("informe --product <asr|bio|trd|tts> ou --all.")
    if args.product not in PRODUCTS:
        _fail(f"produto inválido: {args.product!r} (use um de {', '.join(PRODUCTS)}).")
    return [args.product]


def cmd_ingest(args: argparse.Namespace, settings: RagSettings) -> int:
    _validate_settings(settings, needs_llm=False)
    pipeline = build_pipeline(settings)
    rebuild = bool(getattr(args, "rebuild", False))
    for product in _resolve_products(args):
        report = pipeline.ingest_product(product, rebuild=rebuild)
        print(
            f"[{product}] docs={report.docs_read} chunks={report.chunks_indexed} "
            f"falhas={report.embedding_failures} removidos={report.removed_obsolete}"
        )
    return 0


def cmd_query(args: argparse.Namespace, settings: RagSettings) -> int:
    _validate_settings(settings, needs_llm=True)
    product = _resolve_products(args)[0]
    try:
        agent = build_agent(product, settings)
        answer = agent.answer(args.question)
    except Exception as exc:  # noqa: BLE001 - erro tratado, sem vazar stack ao usuário
        logger.error("query_error", product=product, error=str(exc))
        print("Erro ao processar a consulta. Verifique os logs.", file=sys.stderr)
        return 1
    print(answer.answer)
    if answer.sources:
        print("\nFontes:")
        for src in answer.sources:
            print(f"- {src.title}: {src.source_url}")
    if answer.used_cache:
        print("\n(resposta do cache Q&A curado)")
    return 0


def cmd_evaluate(args: argparse.Namespace, settings: RagSettings) -> int:
    from src.rag.eval.evaluate import evaluate_product

    _validate_settings(settings, needs_llm=False)
    retriever = build_retriever(settings)
    for product in _resolve_products(args):
        result = evaluate_product(product, settings, retriever=retriever)
        print(
            f"[{product}] total={result.total} hit_rate={result.hit_rate:.3f} "
            f"mrr={result.mrr:.3f}"
        )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rag", description="RAG multi-produto CPQD")
    sub = parser.add_subparsers(dest="command", required=True)

    p_ingest = sub.add_parser("ingest", help="indexa a documentação de um produto")
    p_ingest.add_argument("--product", help="asr | bio | trd | tts")
    p_ingest.add_argument("--all", action="store_true", help="indexa todos os produtos")
    p_ingest.add_argument("--rebuild", action="store_true", help="reindexa do zero")

    p_reindex = sub.add_parser("reindex", help="alias de 'ingest --rebuild'")
    p_reindex.add_argument("--product", help="asr | bio | trd | tts")
    p_reindex.add_argument("--all", action="store_true")

    p_query = sub.add_parser("query", help="consulta o RAG de um produto")
    p_query.add_argument("--product", required=True, help="asr | bio | trd | tts")
    p_query.add_argument("question", help="pergunta em pt-BR")

    p_eval = sub.add_parser("evaluate", help="roda o golden set (hit@k, MRR)")
    p_eval.add_argument("--product", help="asr | bio | trd | tts")
    p_eval.add_argument("--all", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    settings = get_settings()

    if args.command == "ingest":
        return cmd_ingest(args, settings)
    if args.command == "reindex":
        args.rebuild = True
        return cmd_ingest(args, settings)
    if args.command == "query":
        return cmd_query(args, settings)
    if args.command == "evaluate":
        return cmd_evaluate(args, settings)
    parser.error(f"comando desconhecido: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
