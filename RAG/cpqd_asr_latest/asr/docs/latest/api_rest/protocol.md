---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/api_rest/protocol.html"
title: "Protocolo — Documentação Reconhecimento de Fala 3.6.1"
---

# Protocolo — Documentação Reconhecimento de Fala 3.6.1

# Protocolo[¶](#protocolo "Link permanente para este título")

A API ASR REST oferece “métodos” para acionar as funções do servidor. A
conexão HTTP entre cliente e servidor é estabelecida de maneira padrão. A
operação é realizada e o resultado é devolvido na resposta HTTP no momento que é
obtido.

A versão atual da API ASR REST é composta pelos seguintes métodos.

Table 12 Métodos da API ASR REST[¶](#id1 "Permalink to this table")

| Método | Descrição |
| --- | --- |
| recognize | Realiza o reconhecimento de fala de um áudio enviado para o serviço. O conteúdo do áudio deve ser enviado no corpo da requisição HTTP POST. O reconhecimento é realizado de forma síncrona e o resultado devolvido na resposta HTTP. |
| interpret | Realiza a interpretação semântica de um texto fornecido pelo cliente, usando a gramática indicada. O texto é ser enviado no corpo da mensagem HTTP. O reconhecimento é realizado de forma síncrona e o resultado devolvido na resposta HTTP. |
