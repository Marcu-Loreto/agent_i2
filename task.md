# Plano de Implementação — RAG Multi-Produto

- [ ] 1. Estrutura base, configuração e modelos
  - Criar pacote `apps/backend/src/rag/` com `__init__.py`.
  - Implementar `config.py` (`RagSettings` com pydantic-settings, prefixo `RAG_`,
    `.env`), incluindo `source_dirs`, backend vetorial, embeddings e limiares.
  - Implementar `models.py` (`Chunk`, `Source`, `RetrievedChunk`, `RagAnswer`).
  - Adicionar dependências ao backend (`langchain`, `langchain-openai`, `chromadb`,
    `rank-bm25`, `pgvector`/`psycopg` opcional) e criar `.env.example` com todas as
    variáveis `RAG_*`.
  - _Requisitos: 10.1, 10.2, 10.5_

- [ ] 2. Loader de documentos e parsing de front-matter
  - [ ] 2.1 Implementar `ingestion/loader.py` lendo `.md` recursivamente por produto
        e separando front-matter (`source_url`, `title`) do corpo.
    - Fallback para `doc_path` quando o front-matter faltar, com log de aviso.
    - _Requisitos: 1.1, 1.2, 1.3, 1.5_
  - [ ] 2.2 Escrever testes unitários do loader (front-matter presente, ausente,
        malformado) em `src/tests/unit/rag/`.
    - _Requisitos: 1.2, 1.3_

- [ ] 3. Chunking por cabeçalho com ids determinísticos
  - [ ] 3.1 Implementar `ingestion/chunker.py` (split por cabeçalho + split secundário
        por tamanho com overlap), anexando `product`, `source_url`, `title`,
        `section_path`, `doc_path`.
    - Gerar id determinístico `sha256(product + doc_path + section_path + texto)`.
    - Evitar quebrar blocos de código quando possível.
    - _Requisitos: 2.1, 2.2, 2.3, 2.4, 2.5_
  - [ ] 3.2 Testes unitários: mesmo conteúdo → mesmo id; respeito ao tamanho máximo;
        metadados presentes em todos os chunks.
    - _Requisitos: 2.2, 2.5_

- [ ] 4. Provedor de embeddings plugável
  - [ ] 4.1 Implementar `ingestion/embedder.py` com seleção por config (OpenAI / HF),
        processamento em lote e retry com backoff.
    - Reportar chunks que falharam; não vazar segredos no log.
    - _Requisitos: 3.1, 3.2, 3.3, 3.4, 11.3_
  - [ ] 4.2 Implementar um `FakeEmbedder` determinístico para testes (sem rede).
    - _Requisitos: 3.4_

- [ ] 5. Vector store com isolamento por produto
  - [ ] 5.1 Definir interface `stores/base.py` (`upsert`, `query`, `delete_missing`).
    - _Requisitos: 4.1, 4.2, 4.4_
  - [ ] 5.2 Implementar `stores/chroma_store.py` (backend dev, persistência local,
        coleção por produto).
    - _Requisitos: 4.1, 4.2, 4.3_
  - [ ] 5.3 Implementar `stores/pgvector_store.py` (backend prod via `DATABASE_URL`).
    - _Requisitos: 4.3_
  - [ ] 5.4 Implementar upsert idempotente e `delete_missing` (remoção de obsoletos)
        para reindexação.
    - _Requisitos: 4.4, 4.5, 8.2_
  - [ ] 5.5 Teste de integração: isolamento entre namespaces (consulta em `asr` nunca
        retorna chunk de `trd`).
    - _Requisitos: 4.1, 4.2_

- [ ] 6. Índice lexical BM25 por produto
  - Implementar `stores/bm25_index.py` (construção por produto, busca top-N,
    tokenização que preserve identificadores técnicos).
  - _Requisitos: 5.1, 5.3_

- [ ] 7. Recuperação híbrida com RRF e filtros
  - [ ] 7.1 Implementar `retrieval/hybrid.py` combinando vetorial + BM25 via Reciprocal
        Rank Fusion, com pesos/`rrf_k`/`top_k` configuráveis e filtro por metadados.
    - Descartar resultados abaixo de `relevance_threshold`.
    - _Requisitos: 5.1, 5.2, 5.3, 5.4, 5.5_
  - [ ] 7.2 Testes unitários do RRF (ordenação esperada) e do filtro de metadados;
        teste de match exato de identificador técnico (ex.: `session_timeout`).
    - _Requisitos: 5.2, 5.3, 5.5_

- [ ] 8. Pipeline de ingestão e metadados de indexação
  - [ ] 8.1 Implementar `ingestion/pipeline.py` orquestrando loader → chunker →
        embedder → vector store → BM25, com relatório (lidos, chunks, falhas) por produto.
    - Registrar `index_meta.json` (data, versão, modelo de embedding, contagem).
    - _Requisitos: 1.4, 4.4, 8.1, 8.2, 8.3, 11.1_
  - [ ] 8.2 Teste de integração ponta a ponta com Chroma + `FakeEmbedder` sobre uma
        amostra de cada produto.
    - _Requisitos: 1.1, 4.4_

- [ ] 9. Agente de RAG por produto
  - [ ] 9.1 Implementar `agents/product_rag_agent.py`: recebe `(product, question)`,
        recupera via híbrido, monta prompt com trechos e gera resposta em pt-BR citando
        fontes (`source_url`) deduplicadas. LLM selecionável por config.
    - _Requisitos: 6.1, 6.2, 6.4, 6.5, 7.1, 7.2, 7.3_
  - [ ] 9.2 Resposta padrão "sem informação suficiente" quando abaixo do limiar.
    - _Requisitos: 6.3_
  - [ ] 9.3 Testes (com retriever fake): inclui fontes; deduplica; responde "sem
        informação" quando vazio.
    - _Requisitos: 6.3, 7.1, 7.3_

- [ ] 10. Camada Q&A curada (opcional) e avaliação
  - [ ] 10.1 Implementar `retrieval/qa_cache.py` (carrega `data/golden/<product>.jsonl`,
        match por similaridade acima de `qa_cache_threshold`, desativável por flag).
    - _Requisitos: 9.1, 9.2, 9.4_
  - [ ] 10.2 Implementar `eval/evaluate.py` (roda golden set, reporta hit@k e MRR).
    - _Requisitos: 9.3_
  - [ ] 10.3\* Adicionar métrica opcional de qualidade de resposta (LLM-as-judge).
    - _Requisitos: 9.3_

- [ ] 11. CLI e portabilidade
  - [ ] 11.1 Implementar `cli.py` com `ingest --product/--all [--rebuild]`,
        `query --product`, `evaluate --product`, `reindex`.
    - _Requisitos: 8.1, 10.4_
  - [ ] 11.2 Validação de variáveis obrigatórias com falha rápida e mensagem clara;
        logs estruturados (JSON) em ingestão/consulta/avaliação; erro de consulta tratado.
    - _Requisitos: 10.5, 11.1, 11.2, 11.3_
  - [ ] 11.3 Documentar no `README` do RAG: setup com `uv`/venv, `.env`, comandos de
        ingestão e consulta, alternância dev↔prod.
    - _Requisitos: 10.2, 10.3, 10.4_

- [ ] 12. Verificação final
  - Rodar `ingest --all` sobre `crawl_output/` e validar uma consulta por produto.
  - Rodar `black`, `ruff`, `mypy` e a suíte de testes (`pytest`).
  - _Requisitos: 10.3, 10.4_
- [ ] 13. Classe-base, agentes de produto e registro
  - [ ] 13.1 Implementar `agents/product_type.py` (`ProductType`) e
        `agents/base_product_agent.py` (`SYSTEM_PROMPT`, `product`, tool de RAG, `answer()`).
    - _Requisitos: 12.1, 12.2_
  - [ ] 13.2 Implementar os 4 agentes (`asr/bio/trd/tts_agent.py`) carregando
        `SYSTEM_PROMPT` de `packages/prompts/rag_<product>.md` e amarrados ao namespace.
    - _Requisitos: 12.3_
  - [ ] 13.3 Integrar `model_selector` (simples vs. complexo) e implementar
        `agents/registry.py` (`ProductType` → instância).
    - _Requisitos: 12.4, 12.5_
  - [ ] 13.4 Testes: registro resolve os 4 produtos; agente responde "sem informação"
        abaixo do limiar; fontes deduplicadas.
    - _Requisitos: 12.3, 12.5_

- [ ] 14. Supervisor / roteamento de produto
  - [ ] 14.1 Implementar `agents/supervisor.py`: roteia direto com `product` explícito;
        senão classifica via LLM (`rag_supervisor.md`) retornando produto + confiança.
    - Abaixo do limiar → caminho de esclarecimento; log `event="route"`.
    - _Requisitos: 13.1, 13.2, 13.3, 13.4_
  - [ ] 14.2 Testes: `product` explícito não classifica; baixa confiança pede
        esclarecimento.
    - _Requisitos: 13.1, 13.3_

- [ ] 15. Orquestração LangGraph
  - [ ] 15.1 Implementar `graph/state.py` (`RagState`) e `graph/rag_graph.py`
        (supervisor → agente → finalize), com erro tratado e estado preservado.
    - _Requisitos: 14.1, 14.2, 14.3_
  - [ ] 15.2\* Suporte a histórico multi-turno por `session_id` (opcional/config).
    - _Requisitos: 14.4_
  - [ ] 15.3 Teste de integração do grafo: produto correto, resposta com fontes,
        isolamento entre produtos.
    - _Requisitos: 14.2_

- [ ] 16. Exposição via API REST
  - [ ] 16.1 Implementar `api/v1/routes/rag.py` (`POST /api/v1/rag/query`) e registrar
        no app FastAPI; resposta com `product`, `answer` (pt-BR), `sources`.
    - _Requisitos: 15.1, 15.2_
  - [ ] 16.2 Tratamento de erros: 422 produto inválido; 200 "sem informação" com
        `sources: []`; 500 tratado sem stack trace.
    - _Requisitos: 15.3, 15.4, 15.5_
  - [ ] 16.3 Testes de API (TestClient): 200 com fontes, 422, 500 tratado.
    - _Requisitos: 15.2, 15.3, 15.5_
