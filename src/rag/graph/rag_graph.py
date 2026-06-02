"""Grafo LangGraph: supervisor → agente de produto → finalize (Req 14).

Estado tipado (``RagState``) flui entre os nós. Erros em qualquer etapa são
tratados, preservando o que já foi computado no estado.
"""

from __future__ import annotations

from typing import Any

from langgraph.graph import END, START, StateGraph

from src.rag.agents.registry import AgentRegistry
from src.rag.agents.supervisor import CLARIFY_MESSAGE, Supervisor
from src.rag.config import RagSettings, get_settings
from src.rag.graph.state import RagState
from src.rag.logging import get_logger
from src.rag.models import RagAnswer

logger = get_logger(__name__)


class RagGraph:
    """Encapsula a construção e a invocação do grafo de RAG."""

    def __init__(
        self,
        supervisor: Supervisor,
        registry: AgentRegistry,
        settings: RagSettings | None = None,
    ) -> None:
        self._supervisor = supervisor
        self._registry = registry
        self._settings = settings or get_settings()
        self._compiled = self._build()

    # --- nós ---------------------------------------------------------------
    def _supervisor_node(self, state: RagState) -> dict[str, Any]:
        decision = self._supervisor.route(state["question"], state.get("product"))
        return {
            "product": decision.product,
            "route_confidence": decision.confidence,
            "needs_clarification": decision.needs_clarification,
        }

    def _agent_node(self, state: RagState) -> dict[str, Any]:
        product = state.get("product")
        if product is None:
            return {"error": "produto não resolvido", "answer": CLARIFY_MESSAGE, "sources": []}
        try:
            agent = self._registry.get(product)
            answer = agent.answer(state["question"], history=state.get("history"))
            return {
                "answer": answer.answer,
                "sources": answer.sources,
                "used_cache": answer.used_cache,
            }
        except Exception as exc:  # noqa: BLE001 - erro tratado, estado preservado
            logger.error("agent_node_error", product=product.value, error=str(exc))
            return {
                "error": "falha ao gerar a resposta",
                "answer": "Ocorreu um erro ao processar a consulta.",
                "sources": [],
            }

    def _clarify_node(self, state: RagState) -> dict[str, Any]:
        return {"answer": CLARIFY_MESSAGE, "sources": []}

    def _finalize_node(self, state: RagState) -> dict[str, Any]:
        # Garante presença mínima de campos na resposta final.
        return {
            "answer": state.get("answer", ""),
            "sources": state.get("sources", []),
        }

    # --- roteamento condicional -------------------------------------------
    @staticmethod
    def _route_decision(state: RagState) -> str:
        return "clarify" if state.get("needs_clarification") else "agent"

    # --- construção --------------------------------------------------------
    def _build(self) -> Any:
        builder: StateGraph = StateGraph(RagState)
        builder.add_node("supervisor", self._supervisor_node)
        builder.add_node("agent", self._agent_node)
        builder.add_node("clarify", self._clarify_node)
        builder.add_node("finalize", self._finalize_node)

        builder.add_edge(START, "supervisor")
        builder.add_conditional_edges(
            "supervisor",
            self._route_decision,
            {"agent": "agent", "clarify": "clarify"},
        )
        builder.add_edge("agent", "finalize")
        builder.add_edge("clarify", END)
        builder.add_edge("finalize", END)
        return builder.compile()

    # --- API pública -------------------------------------------------------
    def run(
        self,
        question: str,
        product: Any = None,
        history: list[dict[str, str]] | None = None,
    ) -> RagAnswer:
        initial: RagState = {"question": question, "product": product}
        if history:
            initial["history"] = history
        final: RagState = self._compiled.invoke(initial)
        resolved = final.get("product")
        return RagAnswer(
            product=resolved.value if resolved is not None else "",
            answer=final.get("answer", ""),
            sources=final.get("sources", []),
            used_cache=final.get("used_cache", False),
        )


def build_rag_graph(settings: RagSettings | None = None) -> RagGraph:
    """Monta o grafo com supervisor e registro padrão."""
    from src.rag.agents.llm import build_llm_client

    settings = settings or get_settings()
    llm = build_llm_client(settings)
    supervisor = Supervisor(settings, llm)
    registry = AgentRegistry(settings=settings, llm=llm)
    return RagGraph(supervisor, registry, settings)
