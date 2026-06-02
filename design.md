# Design — RAG Multi-Produto (ASR, BIO, TRD, TTS)

## Visão Geral

O sistema é um pipeline de ingestão + um serviço de consulta. A ingestão lê os
Markdown de `crawl_output/`, divide em chunks por cabeçalho, gera embeddings e
grava em um índice vetorial particionado por produto. A consulta recebe uma
pergunta, recupera trechos via busca híbrida (vetorial + BM25) restrita ao
namespace do produto, e um agente LLM compõe a resposta em pt-BR com citação das
fontes.

Princípios de design:

- **Isolamento por produto**: um namespace/coleção por produto; nenhuma consulta
  cruza produtos.
- **Portabilidade**: backends plugáveis via config (dev leve → prod gerenciado).
- **Idempotência**: ids de chunk determinísticos permitem reindexação segura.
- **Rastreabilidade**: `source_url`/`title` percorrem todo o fluxo até a resposta.

## Arquitetura

```mermaid
flowchart TD
    subgraph Ingestao["Pipeline de Ingestão (offline)"]
        A[crawl_output/*.md] --> B[Loader + parse front-matter]
        B --> C[Markdown Header Chunker]
        C --> D[Embeddings em lote]
        D --> E[(Vector Store<br/>namespace por produto)]
        C --> F[(Índice BM25<br/>por produto)]
    end

    subgraph Consulta["Serviço de Consulta (online)"]
        Q[Pergunta + product] --> R[Hybrid Retriever]
        R -->|vetorial| E
        R -->|lexical| F
        R --> S[Fusão RRF + filtro metadados]
        S --> T[Agente LLM do produto]
        QA[(Q&A curado<br/>opcional)] -. cache .-> T
        T --> U[Resposta pt-BR + fontes]
    end
```

## Stack e Decisões

Alinhado ao stack do projeto (Python 3.11+, LangChain, langchain-openai, Postgres,
Redis, structlog, Pydantic v2).

| Preocupação    | Dev (padrão)                    | Produção                              |
| -------------- | ------------------------------- | ------------------------------------- |
| Vector store   | Chroma (persistência local)     | pgvector (Postgres) ou Redis          |
| Índice lexical | BM25 em memória (`rank_bm25`)   | mesmo, reconstruído na carga          |
| Embeddings     | OpenAI `text-embedding-3-large` | igual, ou `bge-m3` self-hosted        |
| LLM (geração)  | configurável                    | GPT-4o (complexo) / MiniMax (simples) |
| Config         | `.env` + pydantic-settings      | variáveis de ambiente                 |
| Logs           | structlog (JSON)                | structlog (JSON)                      |

Decisões-chave:

- **Chunking por cabeçalho** (`MarkdownHeaderTextSplitter`) + split secundário por
  tamanho com overlap. Preserva contexto e evita cortar blocos de código.
- **Busca híbrida com RRF**: combina rank vetorial e BM25 sem precisar normalizar
  escalas. Pesos configuráveis. Justifica-se pelos muitos identificadores exatos
  na doc CPQD (códigos de erro, nomes de método REST/gRPC, parâmetros de config).
- **Id determinístico de chunk**: `sha256(product + doc_path + section_path + texto)`
  → upsert idempotente e remoção de obsoletos na reindexação.
- **Q&A curado como camada opcional**: cache determinístico para FAQ crítico e
  golden set para avaliação; desativável por flag.

## Estrutura de Diretórios (proposta)

```
apps/backend/src/rag/
├── config.py            # Settings (pydantic-settings) específicas do RAG
├── models.py            # Pydantic: Chunk, RetrievedChunk, RagAnswer, Source
├── ingestion/
│   ├── loader.py        # lê .md, separa front-matter (Req 1)
│   ├── chunker.py       # chunking por cabeçalho + overlap (Req 2)
│   ├── embedder.py      # provedor de embeddings plugável (Req 3)
│   └── pipeline.py      # orquestra ingestão por produto (Req 1,4,8)
├── stores/
│   ├── base.py          # interface VectorStore (upsert/query/delete)
│   ├── chroma_store.py  # backend dev (Req 4)
│   ├── pgvector_store.py# backend prod (Req 4)
│   └── bm25_index.py    # índice lexical por produto (Req 5)
├── retrieval/
│   ├── hybrid.py        # recuperação híbrida + RRF + filtros (Req 5)
│   └── qa_cache.py      # Q&A curado opcional (Req 9)
├── agents/
│   └── product_rag_agent.py  # agente por produto (Req 6,7)
├── eval/
│   └── evaluate.py      # golden set, hit@k, MRR (Req 9)
└── cli.py               # comandos: ingest / query / evaluate / reindex (Req 8,10)

apps/backend/src/rag/data/
├── golden/              # <product>.jsonl (pares P/R curados)
└── index_meta.json      # metadados de indexação por coleção (Req 8)
```

## Componentes e Interfaces

### Configuração (Req 10)

```python
class RagSettings(BaseSettings):
    # caminhos produto -> diretório
    source_dirs: dict[str, str] = {
        "trd": "crawl_output/cpqd_trd_3.13.0",
        "bio": "crawl_output/cpqd_bio_latest",
        "asr": "crawl_output/cpqd_asr_latest",
        "tts": "crawl_output/cpqd_tts_latest",
    }
    vector_backend: str = "chroma"          # chroma | pgvector | redis
    vector_path: str = ".rag_index"          # dev (chroma)
    database_url: str | None = None          # prod (pgvector)
    embedding_provider: str = "openai"       # openai | hf
    embedding_model: str = "text-embedding-3-large"
    chunk_max_tokens: int = 800
    chunk_overlap: int = 120
    top_k: int = 6
    rrf_k: int = 60
    qa_cache_enabled: bool = False
    qa_cache_threshold: float = 0.92
    relevance_threshold: float = 0.2
    model_config = SettingsConfigDict(env_prefix="RAG_", env_file=".env")
```

### Modelos de domínio

```python
class Chunk(BaseModel):
    id: str                  # sha256 determinístico
    product: str
    text: str
    source_url: str
    title: str
    section_path: str        # "api_rest > methods > RestSynthesize"
    doc_path: str

class Source(BaseModel):
    source_url: str
    title: str

class RetrievedChunk(BaseModel):
    chunk: Chunk
    score: float

class RagAnswer(BaseModel):
    product: str
    answer: str              # pt-BR
    sources: list[Source]    # deduplicadas
    used_cache: bool = False
```

### Interface do Vector Store (Req 4)

```python
class VectorStore(Protocol):
    def upsert(self, product: str, chunks: list[Chunk],
               vectors: list[list[float]]) -> None: ...
    def query(self, product: str, vector: list[float], top_k: int,
              where: dict | None = None) -> list[RetrievedChunk]: ...
    def delete_missing(self, product: str, keep_ids: set[str]) -> int: ...
```

### Recuperação híbrida (Req 5)

1. Gera embedding da consulta e busca `top_k * 2` no vetorial (namespace do produto).
2. Busca `top_k * 2` no BM25 do mesmo produto.
3. Funde por **Reciprocal Rank Fusion**: `score = Σ 1 / (rrf_k + rank_i)`.
4. Aplica filtro de metadados opcional (`where`).
5. Corta para `top_k`; descarta itens abaixo de `relevance_threshold`.

### Agente por produto (Req 6, 7)

- Entrada: `(product, question)`. Recupera trechos via híbrido.
- SE vazio/abaixo do limiar → resposta padrão "sem informação suficiente na
  documentação".
- SENÃO → prompt com trechos + instrução de responder **em pt-BR**, citando apenas
  o conteúdo recuperado. Monta `RagAnswer` com fontes deduplicadas por `source_url`.
- LLM selecionável por config (estratégia simples/complexo).

### CLI (Req 8, 10)

```
python -m src.rag.cli ingest --product asr [--rebuild]
python -m src.rag.cli ingest --all
python -m src.rag.cli query --product tts "como sintetizar via REST com SSML?"
python -m src.rag.cli evaluate --product asr
```

## Fluxo de Ingestão (detalhe)

```mermaid
sequenceDiagram
    participant CLI
    participant P as Pipeline
    participant L as Loader
    participant C as Chunker
    participant E as Embedder
    participant V as VectorStore
    participant B as BM25Index
    CLI->>P: ingest(product)
    P->>L: load_dir(source_dir)
    L-->>P: docs[] (texto + front-matter)
    P->>C: split(docs)
    C-->>P: chunks[] (id determinístico)
    P->>E: embed(chunks.text) em lotes
    E-->>P: vectors[]
    P->>V: upsert(product, chunks, vectors)
    P->>V: delete_missing(product, keep_ids)
    P->>B: build(product, chunks)
    P-->>CLI: relatório (lidos, chunks, falhas)
```

## Tratamento de Erros (Req 11)

- **Variável obrigatória ausente** (ex.: `OPENAI_API_KEY` no provedor openai):
  falha rápida na inicialização com mensagem indicando a variável.
- **Falha de embedding por chunk**: log de erro, segue; relatório final lista ids
  que falharam; código de saída ≠ 0 se houver falhas em modo estrito.
- **Falha de consulta**: erro tratado e mensagem amigável; stack trace só no log.
- **Segredos**: nunca logar valores de chaves; logar apenas nomes/flags.

## Estratégia de Testes

- **Unitários**: parsing de front-matter (incl. ausente), ids determinísticos
  (mesmo conteúdo → mesmo id), RRF (ordenação esperada), filtro de metadados,
  resposta "sem informação" abaixo do limiar.
- **Integração** (com store local Chroma + embedder fake determinístico):
  ingestão de uma amostra por produto e recuperação retornando o chunk esperado;
  isolamento entre namespaces (consulta em `asr` nunca retorna chunk de `trd`).
- **Avaliação**: `evaluate` roda golden set e reporta hit@k e MRR; usado em CI como
  limiar de qualidade não-bloqueante inicialmente.
- Testes espelham `src/` em `src/tests/` (unit/integration), conforme convenção.

## Portabilidade (Req 10)

- Dev: `RAG_VECTOR_BACKEND=chroma`, índice em arquivo (`.rag_index/`), sem serviços
  externos além da API de embeddings.
- Prod: `RAG_VECTOR_BACKEND=pgvector` + `DATABASE_URL`, ou `redis` + `REDIS_URL`.
- `.env.example` documenta todas as variáveis `RAG_*` e chaves de provedor.
- Comando único de bootstrap: `ingest --all` reconstrói todos os índices a partir de
  `crawl_output/`.

## Camada de Agentes (integração LangGraph + API)

Segue as convenções do projeto: agentes estendem uma classe-base com `SYSTEM_PROMPT`

- tipo, prompts ficam em `packages/prompts/`, LLM via `model_selector`, logs via
  `get_logger`, rotas sob `/api/v1/`. O fluxo de RAG roda em um grafo próprio (separado
  do grafo de relatórios) com estado tipado dedicado.

### Estrutura adicional

```
apps/backend/src/rag/agents/
├── product_type.py          # enum ProductType (asr|bio|trd|tts)
├── base_product_agent.py    # BaseProductAgent (SYSTEM_PROMPT, product, tool RAG)
├── asr_agent.py             # AsrAgent
├── bio_agent.py             # BioAgent
├── trd_agent.py             # TrdAgent
├── tts_agent.py             # TtsAgent
├── registry.py              # ProductType -> instância (fábrica/registro)
└── supervisor.py            # roteamento (explícito ou por classificação)

apps/backend/src/rag/graph/
├── state.py                 # RagState (TypedDict)
└── rag_graph.py             # grafo LangGraph: supervisor -> agente -> finalize

apps/backend/src/api/v1/routes/
└── rag.py                   # endpoints /api/v1/rag

packages/prompts/
├── rag_asr.md  rag_bio.md  rag_trd.md  rag_tts.md   # SYSTEM_PROMPT por produto
└── rag_supervisor.md                                # prompt de classificação
```

### Classe-base e agentes

```python
class ProductType(str, Enum):
    ASR = "asr"; BIO = "bio"; TRD = "trd"; TTS = "tts"

class BaseProductAgent:
    product: ProductType
    SYSTEM_PROMPT: str                 # carregado de packages/prompts/rag_<product>.md

    def __init__(self, retriever: HybridRetriever, llm):  # llm via model_selector
        ...

    def answer(self, question: str, history: list | None = None) -> RagAnswer:
        # 1) retriever.search(self.product, question) -> trechos do namespace
        # 2) se abaixo do limiar -> RagAnswer "sem informação suficiente"
        # 3) compõe prompt (SYSTEM_PROMPT + trechos) e gera resposta pt-BR
        # 4) RagAnswer com fontes deduplicadas por source_url
        ...
```

Cada agente concreto apenas fixa `product` e carrega seu `SYSTEM_PROMPT`. O retriever
já restringe ao namespace do produto (Req 4.2), garantindo isolamento.

### Estado do grafo

```python
class RagState(TypedDict, total=False):
    question: str
    product: ProductType | None      # informado ou resolvido pelo supervisor
    route_confidence: float
    retrieved: list[RetrievedChunk]
    answer: str
    sources: list[Source]
    history: list[dict]              # multi-turno opcional
    error: str | None
```

### Grafo (supervisor → agente → finalize)

```mermaid
flowchart LR
    Q[entrada: question, product?] --> SUP{Supervisor}
    SUP -->|product explícito| AG[Agente do produto]
    SUP -->|classifica| AG
    SUP -->|baixa confiança| CLAR[Pede esclarecimento]
    AG --> RET[Retriever híbrido<br/>namespace do produto]
    RET --> GEN[Geração pt-BR]
    GEN --> FIN[Finalize: answer + fontes]
```

- **Supervisor** (`supervisor.py`): se `product` veio na requisição, roteia direto;
  senão, classifica via LLM (prompt `rag_supervisor.md`) retornando produto +
  confiança. Abaixo do limiar → nó de esclarecimento. Loga `event="route"`.
- **Agente do produto**: resolve a instância via `registry.py`, chama `answer()`.
- **Finalize**: monta `RagAnswer`, deduplica fontes, registra latência.

### Seleção de LLM

`model_selector` decide o modelo por tarefa: classificação do supervisor = tarefa
"simples"; geração da resposta = "complexo" (configurável por produto). Sem hardcode.

### API REST (`/api/v1/rag`)

```python
# POST /api/v1/rag/query   body: { "question": str, "product": str | null, "session_id": str | null }
# resposta: { "product": str, "answer": str, "sources": [ {source_url, title} ] }
```

- `product` inválido → 422; sem contexto → 200 com resposta padrão e `sources: []`;
  erro interno → 500 tratado (detalhe só no log). Registrada no router da API v1.

### Testes da camada de agentes

- **Unitários**: carregamento de `SYSTEM_PROMPT`; `registry` resolve os 4 produtos;
  agente retorna "sem informação" abaixo do limiar; fontes deduplicadas.
- **Supervisor**: `product` explícito não dispara classificação; classificação abaixo
  do limiar gera esclarecimento.
- **Grafo (integração)**: pergunta → produto correto → resposta com fontes; isolamento
  (pergunta de ASR não retorna fonte de TRD).
- **API**: 200 com fontes; 422 produto inválido; 500 não vaza stack trace.
