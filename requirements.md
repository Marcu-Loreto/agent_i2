# Requisitos — RAG Multi-Produto (ASR, BIO, TRD, TTS)

## Introdução

Sistema de RAG (Retrieval-Augmented Generation) para quatro produtos de fala da
CPQD — **ASR** (Reconhecimento de Fala), **BIO** (Biometria de Voz), **TRD**
(Transcrição de Diálogos) e **TTS** (Texto-Fala).

O sistema indexa a documentação técnica já coletada em Markdown (pasta
`crawl_output/`) e expõe, para cada produto, um agente com seu **próprio RAG
isolado**. O motor de recuperação é um **banco vetorial com busca híbrida**
(vetorial + lexical/BM25), com uma camada **opcional de Q&A curada** usada como
cache determinístico e como conjunto de avaliação (golden set).

A Spec é **portátil**: roda em outro ambiente apenas com configuração via
variáveis de ambiente, com um caminho de desenvolvimento (local, leve) e um
caminho de produção (Postgres/pgvector ou Redis).

### Corpus de referência (já coletado)

| Produto | Diretório de origem    | Páginas (aprox.) |
| ------- | ---------------------- | ---------------- |
| TRD     | `RAG/cpqd_trd_3.13.0/` | 24               |
| BIO     | `RAG/cpqd_bio_latest/` | 22               |
| ASR     | `RAG/cpqd_asr_latest/` | 92               |
| TTS     | `RAG/cpqd_tts_latest/` | 172              |

Cada `.md` tem front-matter com `source_url` e `title`, e a estrutura de pastas
espelha o caminho das URLs (usável como metadado de seção).

## Glossário

- **Produto**: um dos quatro domínios (`asr`, `bio`, `trd`, `tts`).
- **Namespace/Coleção**: partição lógica do índice vetorial por produto.
- **Chunk**: trecho de documento indexado, com metadados de origem.
- **Busca híbrida**: recuperação vetorial (semântica) + lexical (BM25) com fusão.
- **Golden set**: conjunto curado de perguntas/respostas para avaliação.

## Requisitos

### Requisito 1 — Ingestão da documentação coletada

**História:** Como engenheiro de dados, quero ingerir os Markdown de
`crawl_output/`, para que toda a documentação dos quatro produtos fique disponível
para indexação.

#### Critérios de Aceitação

1. QUANDO o pipeline de ingestão roda para um produto ENTÃO o sistema DEVE ler
   recursivamente todos os `.md` do diretório de origem daquele produto.
2. QUANDO um `.md` é lido ENTÃO o sistema DEVE extrair o front-matter (`source_url`,
   `title`) e separá-lo do corpo.
3. SE um arquivo não tiver front-matter válido ENTÃO o sistema DEVE registrar aviso
   (log estruturado) e usar o caminho do arquivo como `source_url` de fallback.
4. QUANDO a ingestão termina ENTÃO o sistema DEVE registrar contagem de arquivos
   lidos, ignorados e com erro por produto.
5. O sistema DEVE permitir configurar o mapeamento produto → diretório via config
   (sem caminhos absolutos hardcoded).

### Requisito 2 — Chunking preservando estrutura e metadados

**História:** Como engenheiro de RAG, quero dividir os documentos por cabeçalhos
Markdown, para que cada chunk seja coeso e rastreável.

#### Critérios de Aceitação

1. QUANDO um documento é dividido ENTÃO o sistema DEVE usar cabeçalhos Markdown
   (`#`, `##`, `###`) como limites primários.
2. QUANDO um chunk é gerado ENTÃO DEVE conter os metadados: `product`, `source_url`,
   `title`, `section_path` (hierarquia de cabeçalhos) e `doc_path` (caminho relativo).
3. SE um chunk exceder o tamanho máximo configurável ENTÃO DEVE ser subdividido com
   overlap configurável.
4. O sistema NÃO DEVE quebrar blocos de código no meio quando evitável.
5. QUANDO o chunking termina ENTÃO cada chunk DEVE ter id estável e determinístico
   (hash de conteúdo + origem) para reindexação idempotente.

### Requisito 3 — Geração de embeddings multilíngues

**História:** Como engenheiro de RAG, quero embeddings com bom desempenho em pt-BR.

#### Critérios de Aceitação

1. O sistema DEVE permitir escolher o provedor via config (ex.: OpenAI
   `text-embedding-3-large` ou self-hosted `bge-m3`/`multilingual-e5`).
2. QUANDO embeddings são gerados ENTÃO DEVE processar em lotes com tamanho
   configurável e tratar rate limit (retry com backoff).
3. SE a geração falhar para um chunk ENTÃO DEVE registrar o erro, prosseguir e
   reportar os chunks que falharam ao final.
4. A dimensão do embedding DEVE ser consistente dentro de uma mesma coleção.

### Requisito 4 — Armazenamento vetorial com isolamento por produto

**História:** Como arquiteto, quero índice separado por produto, sem contaminação
cruzada.

#### Critérios de Aceitação

1. O sistema DEVE armazenar vetores em coleções/namespaces separados por produto
   (`asr`, `bio`, `trd`, `tts`).
2. QUANDO um agente consulta ENTÃO DEVE restringir a recuperação ao namespace do
   produto.
3. O sistema DEVE suportar pelo menos dois backends via config: dev (Chroma/FAISS
   local) e prod (pgvector no Postgres ou Redis Stack).
4. QUANDO um produto é reindexado ENTÃO DEVE atualizar a coleção de forma idempotente
   (upsert por id de chunk), sem duplicar.
5. O sistema DEVE permitir reindexar um único produto sem afetar os demais.

### Requisito 5 — Busca híbrida (vetorial + lexical)

**História:** Como usuário, quero que termos técnicos exatos (códigos de erro, nomes
de método, parâmetros) sejam recuperados de forma confiável.

#### Critérios de Aceitação

1. QUANDO uma consulta chega ENTÃO o sistema DEVE executar recuperação vetorial E
   lexical (BM25) e fundir os resultados.
2. O método de fusão (ex.: Reciprocal Rank Fusion) e os pesos DEVEM ser configuráveis.
3. QUANDO a consulta contém identificadores exatos (`session_timeout`,
   `RestSynthesizeSSML`, `ws_codes`) ENTÃO esses termos DEVEM ser priorizáveis pelo
   componente lexical.
4. O `top_k` DEVE ser configurável.
5. O sistema DEVE suportar filtro por metadados (ex.: `section_path` iniciando por
   `api_rest`) combinado à busca híbrida.

### Requisito 6 — Quatro agentes, um RAG por produto

**História:** Como desenvolvedor da plataforma, quero quatro agentes, cada um
consultando apenas seu próprio RAG.

#### Critérios de Aceitação

1. O sistema DEVE expor uma interface de consulta por produto que receba uma pergunta
   e retorne resposta fundamentada nos trechos recuperados.
2. QUANDO um agente responde ENTÃO a resposta DEVE incluir as fontes (`source_url`).
3. SE nenhum trecho relevante for encontrado acima de um limiar ENTÃO o agente DEVE
   dizer que não há informação suficiente, sem inventar.
4. As respostas DEVEM estar em Português do Brasil (pt-BR).
5. O sistema DEVE permitir trocar o LLM por produto/tarefa via config (simples vs.
   complexo).

### Requisito 7 — Citação de fontes e rastreabilidade

**História:** Como usuário, quero saber de onde veio cada informação.

#### Critérios de Aceitação

1. QUANDO uma resposta é gerada ENTÃO DEVE listar as URLs de origem dos trechos usados.
2. O sistema DEVE preservar `source_url` e `title` do chunk até a resposta final.
3. SE o mesmo conteúdo aparecer em vários trechos ENTÃO as fontes DEVEM ser
   deduplicadas.

### Requisito 8 — Reindexação e atualização por versão

**História:** Como operador, quero reindexar quando uma nova versão for publicada.

#### Critérios de Aceitação

1. O sistema DEVE oferecer comando/script para reexecutar a ingestão de um produto a
   partir de um diretório atualizado.
2. QUANDO um documento muda ENTÃO a reindexação DEVE atualizar só os chunks afetados
   (via hash) e remover os obsoletos.
3. O sistema DEVE registrar metadados de indexação (data, versão, modelo de embedding,
   contagem de chunks) por coleção.

### Requisito 9 — Camada Q&A curada e avaliação

**História:** Como mantenedor da qualidade, quero um golden set como cache e base de
avaliação.

#### Critérios de Aceitação

1. O sistema DEVE permitir definir, por produto, um arquivo de pares P/R curados.
2. QUANDO uma pergunta corresponde (acima de limiar) a uma entrada curada ENTÃO o
   sistema PODE retornar a resposta curada (modo cache opcional/configurável).
3. O sistema DEVE oferecer comando de avaliação que rode o golden set e reporte
   métricas (hit@k, MRR) e, opcionalmente, qualidade da resposta.
4. A camada Q&A DEVE ser complementar e desativável; o vetorial é o motor principal.

### Requisito 10 — Portabilidade entre ambientes

**História:** Como usuário que vai rodar em outro ambiente, quero configurar tudo por
variáveis de ambiente.

#### Critérios de Aceitação

1. Toda config dependente de ambiente (chaves de API, URLs de banco, provedor de
   embeddings, backend vetorial, caminhos) DEVE vir de variáveis de ambiente com
   padrões sensatos para dev.
2. O sistema DEVE incluir `.env.example` documentando todas as variáveis.
3. O sistema DEVE rodar em dev sem dependências pesadas (vetorial local em arquivo) e
   em prod com backend gerenciado, alternando só via config.
4. O sistema DEVE fornecer setup reproduzível (gerenciador de pacotes, comando único
   de ingestão, comando único de consulta).
5. SE uma variável obrigatória faltar ENTÃO o sistema DEVE falhar rápido com mensagem
   clara indicando qual variável configurar.

### Requisito 11 — Observabilidade e tratamento de erros

**História:** Como operador, quero logs estruturados e falhas previsíveis.

#### Critérios de Aceitação

1. O sistema DEVE emitir logs estruturados (JSON) em ingestão, indexação, consulta e
   avaliação, com chaves como `product`, `event`, `count`, `latency_ms`.
2. QUANDO uma consulta falha ENTÃO DEVE retornar erro tratado, sem vazar stack trace
   ao chamador final.
3. O sistema NÃO DEVE registrar segredos (chaves de API) nos logs.

### Requisito 12 — Classe-base e agentes de produto

**História:** Como desenvolvedor da plataforma, quero uma classe-base de agente de
produto (análoga a `BaseReportAgent`), para que os quatro agentes compartilhem
comportamento e cada um tenha seu prompt e seu RAG.

#### Critérios de Aceitação

1. O sistema DEVE definir um enum `ProductType` com `asr`, `bio`, `trd`, `tts`.
2. O sistema DEVE prover uma classe-base `BaseProductAgent` que define `SYSTEM_PROMPT`
   e `product: ProductType`, e expõe a recuperação do RAG do produto como uma tool.
3. CADA agente concreto (ASR, BIO, TRD, TTS) DEVE estender `BaseProductAgent`,
   definir seu `SYSTEM_PROMPT` (em pt-BR, carregado de `packages/prompts/`) e ficar
   amarrado ao namespace do seu produto.
4. QUANDO um agente é instanciado ENTÃO ele DEVE selecionar o LLM via
   `model_selector` (estratégia simples vs. complexo), sem hardcode do modelo.
5. O sistema DEVE registrar os agentes em uma fábrica/registro que resolve
   `ProductType` → instância do agente.

### Requisito 13 — Roteamento de produto (supervisor)

**História:** Como usuário, quero enviar uma pergunta e ter o agente de produto certo
acionado, mesmo quando eu não informar o produto explicitamente.

#### Critérios de Aceitação

1. QUANDO a requisição informa o `product` explicitamente ENTÃO o supervisor DEVE
   rotear direto para o agente daquele produto, sem classificação.
2. QUANDO o `product` não é informado ENTÃO o supervisor DEVE classificar a pergunta
   e escolher um dos quatro produtos.
3. SE a classificação ficar abaixo de um limiar de confiança configurável ENTÃO o
   supervisor DEVE pedir esclarecimento ou indicar ambiguidade, sem adivinhar.
4. O roteamento DEVE ser registrado em log estruturado (`event="route"`, `product`,
   `confidence`).

### Requisito 14 — Orquestração via LangGraph

**História:** Como desenvolvedor, quero os agentes orquestrados em um grafo LangGraph
com estado tipado, para suportar fluxo multi-etapa e multi-turno.

#### Critérios de Aceitação

1. O sistema DEVE definir um estado tipado (`TypedDict`) com a pergunta, o produto
   resolvido, os trechos recuperados, a resposta e as fontes.
2. O grafo DEVE conter, no mínimo, os nós: supervisor (roteamento) → agente de
   produto (recupera + responde) → finalização (monta resposta + fontes).
3. QUANDO uma etapa falha ENTÃO o grafo DEVE encerrar com erro tratado, preservando o
   que já foi computado no estado.
4. O sistema DEVE suportar histórico de conversa (multi-turno) por sessão de forma
   opcional/configurável.

### Requisito 15 — Exposição via API REST

**História:** Como cliente da API, quero endpoints versionados para consultar cada
agente de produto.

#### Critérios de Aceitação

1. O sistema DEVE expor rota(s) sob `/api/v1/` para consulta (ex.:
   `POST /api/v1/rag/query` com `product` opcional, ou `POST /api/v1/rag/{product}/query`).
2. A resposta DEVE incluir `answer` (pt-BR), `sources` (deduplicadas) e o `product`
   efetivamente utilizado.
3. SE o `product` informado for inválido ENTÃO a API DEVE retornar 422 com mensagem
   clara.
4. QUANDO o agente não encontra contexto suficiente ENTÃO a API DEVE retornar 200 com
   a resposta de "sem informação suficiente" e `sources` vazio.
5. A API NÃO DEVE vazar stack traces; erros internos DEVEM retornar 500 com corpo
   tratado e detalhe apenas no log.
