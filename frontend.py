"""Frontend Streamlit: área de conversação com os agentes de RAG por produto.

Interface leve para conversar com os quatro agentes (ASR, BIO, TRD, TTS). O
usuário pode fixar um produto ou deixar o supervisor detectar automaticamente a
partir da pergunta. As respostas são geradas em pt-BR e exibem as fontes citadas.

Execução:
    streamlit run frontend.py

Pré-requisitos:
    1. Índice construído:  python -m src.rag.cli ingest --all
    2. OPENAI_API_KEY configurada no .env (ou endpoint compatível em OPENAI_BASE_URL)
       para a geração das respostas.
"""

from __future__ import annotations

import json
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from src.rag.agents.product_type import (  # noqa: E402 - após load_dotenv
    PRODUCT_DISPLAY_NAMES,
    ProductType,
)
from src.rag.config import RagSettings, get_settings  # noqa: E402
from src.rag.graph.rag_graph import RagGraph, build_rag_graph  # noqa: E402
from src.rag.models import RagAnswer  # noqa: E402

AUTO_LABEL = "Automático (detectar produto)"


# --------------------------------------------------------------------------- #
# Recursos com cache
# --------------------------------------------------------------------------- #
@st.cache_resource(show_spinner=False)
def _build_graph() -> RagGraph:
    """Constrói o grafo de RAG uma única vez por sessão do servidor."""
    return build_rag_graph()


def _load_graph() -> tuple[RagGraph | None, str | None]:
    """Tenta montar o grafo; devolve ``(graph, erro)`` sem vazar stack trace."""
    try:
        return _build_graph(), None
    except Exception as exc:  # noqa: BLE001 - exibe mensagem amigável na UI
        return None, str(exc)


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _index_status(settings: RagSettings) -> dict[str, dict[str, object]]:
    """Lê ``index_meta.json`` para mostrar o que já foi indexado por produto."""
    meta_path = settings.index_path() / "index_meta.json"
    if not meta_path.exists():
        return {}
    try:
        data = json.loads(meta_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def _selected_product(label: str) -> ProductType | None:
    """Converte o rótulo escolhido na barra lateral em ``ProductType`` ou None."""
    if label == AUTO_LABEL:
        return None
    for product, display in PRODUCT_DISPLAY_NAMES.items():
        if display == label:
            return product
    return None


def _history_for_graph() -> list[dict[str, str]]:
    """Histórico multi-turno (sem as fontes) para dar contexto ao agente."""
    return [{"role": msg["role"], "content": msg["content"]} for msg in st.session_state.messages]


def _render_sources(sources: list[dict[str, str]]) -> None:
    if not sources:
        return
    with st.expander(f"Fontes ({len(sources)})"):
        for src in sources:
            title = src.get("title") or src.get("source_url", "")
            url = src.get("source_url", "")
            if url:
                st.markdown(f"- [{title}]({url})")
            else:
                st.markdown(f"- {title}")


# --------------------------------------------------------------------------- #
# Barra lateral
# --------------------------------------------------------------------------- #
def _render_sidebar(settings: RagSettings) -> str:
    with st.sidebar:
        st.header("Configuração")

        options = [AUTO_LABEL] + list(PRODUCT_DISPLAY_NAMES.values())
        product_label = st.selectbox(
            "Produto",
            options,
            help="Escolha um produto ou deixe o supervisor detectar pela pergunta.",
        )

        st.divider()
        st.subheader("Índice")
        status = _index_status(settings)
        if not status:
            st.warning(
                "Nenhum índice encontrado. Rode `python -m src.rag.cli ingest --all` "
                "antes de conversar."
            )
        else:
            for product in PRODUCT_DISPLAY_NAMES:
                info = status.get(product.value, {})
                count = info.get("chunk_count", 0)
                if count:
                    st.caption(f"{product.value.upper()}: {count} chunks")
                else:
                    st.caption(f"{product.value.upper()}: não indexado")

        st.divider()
        st.subheader("Ambiente")
        st.caption(f"Embeddings: {settings.embedding_provider}")
        st.caption(f"Vector store: {settings.vector_backend}")
        st.caption(f"Modelo (geração): {settings.llm_model_complex}")
        st.caption(f"Chave OpenAI: {'configurada' if settings.openai_api_key else 'ausente'}")

        st.divider()
        if st.button("Limpar conversa", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    return product_label


# --------------------------------------------------------------------------- #
# Conversa
# --------------------------------------------------------------------------- #
def _render_history() -> None:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant":
                if msg.get("product"):
                    st.caption(f"Produto: {msg['product'].upper()}")
                _render_sources(msg.get("sources", []))


def _answer(graph: RagGraph, question: str, product: ProductType | None) -> RagAnswer:
    history = _history_for_graph()
    return graph.run(question, product=product, history=history)


def _handle_input(graph: RagGraph | None, error: str | None, product: ProductType | None) -> None:
    question = st.chat_input("Faça uma pergunta sobre ASR, BIO, TRD ou TTS...")
    if not question:
        return

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        if graph is None:
            text = (
                "Não foi possível inicializar os agentes. Verifique se a "
                "`OPENAI_API_KEY` está configurada e se o índice foi construído."
            )
            if error:
                st.caption(f"Detalhe: {error}")
            st.markdown(text)
            st.session_state.messages.append(
                {"role": "assistant", "content": text, "sources": [], "product": ""}
            )
            return

        with st.spinner("Consultando a documentação..."):
            try:
                answer = _answer(graph, question, product)
            except Exception as exc:  # noqa: BLE001 - erro tratado na UI
                text = "Ocorreu um erro ao processar a consulta. Tente novamente."
                st.caption(f"Detalhe: {exc}")
                st.markdown(text)
                st.session_state.messages.append(
                    {"role": "assistant", "content": text, "sources": [], "product": ""}
                )
                return

        st.markdown(answer.answer)
        if answer.product:
            st.caption(f"Produto: {answer.product.upper()}")
        sources = [{"source_url": s.source_url, "title": s.title} for s in answer.sources]
        _render_sources(sources)
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer.answer,
                "sources": sources,
                "product": answer.product,
            }
        )


# --------------------------------------------------------------------------- #
# App
# --------------------------------------------------------------------------- #
def main() -> None:
    st.set_page_config(page_title="RAG CPQD — Conversa", page_icon="💬", layout="wide")
    st.title("💬 Assistente de Documentação CPQD")
    st.caption("Converse com os agentes de RAG dos produtos de fala: ASR, BIO, TRD e TTS.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    settings = get_settings()
    product_label = _render_sidebar(settings)
    product = _selected_product(product_label)

    graph, error = _load_graph()

    _render_history()
    _handle_input(graph, error, product)


if __name__ == "__main__":
    main()
