---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/config_asr/session_timeout.html"
title: "Timeout WebSocket — Documentação Reconhecimento de Fala 3.6.1"
---

# Timeout WebSocket — Documentação Reconhecimento de Fala 3.6.1

# Timeout WebSocket[¶](#timeout-websocket "Link permanente para este título")

Se a sessão WebSocket permanecer inativa, ou seja, sem que nenhuma mensagem seja
enviada pelo cliente, o servidor ASR efetuará o fechamento da sessão por timeout
de inatividade.

## websocket/maxSessionIdleTimeout[¶](#websocket-maxsessionidletimeout "Link permanente para este título")

> **Descrição**: Tempo de timeout da sessão WebSocket.
>
> **Valores**: Inteiro em milissegundos. Valor padrão 60000.
>
> **Local**: `/opt/cpqd/asr/config/server/config.yml`
>
> **Exemplo**: Timeout configurado para 60s.
>
> > ```
> > websocket:
> >   maxSessionIdleTimeout: 60000
> > ```
