---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/config_asr/log_server.html"
title: "Log do servidor ASR — Documentação Reconhecimento de Fala 3.6.1"
---

# Log do servidor ASR — Documentação Reconhecimento de Fala 3.6.1

# Log do servidor ASR[¶](#log-do-servidor-asr "Link permanente para este título")

Parâmetros para configurar o log do servidor ASR.

## logging/level/br.com.cpqd[¶](#logging-level-br-com-cpqd "Link permanente para este título")

> **Descrição**: Define o nível de log do servidor ASR.
>
> **Valores**: DEBUG, INFO, WARN, ERROR. Padrão “WARN”.
>
> **Local**: `/opt/cpqd/asr/config/server/config.yml`
>
> **Exemplo**: Log configurado em DEBUG.
>
> > ```
> > logging:
> >   level:
> >             root: WARN
> >             br.com.cpqd: DEBUG
> > ```
