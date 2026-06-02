---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/config_asr/tuning.html"
title: "Tuning log — Documentação Reconhecimento de Fala 3.6.1"
---

# Tuning log — Documentação Reconhecimento de Fala 3.6.1

# Tuning log[¶](#tuning-log "Link permanente para este título")

Parâmetros para configurar o tuning log.

## tuningLog.enabled[¶](#tuninglog-enabled "Link permanente para este título")

> **Descrição**: Indica se o tuning log está habilitado.
>
> **Valores**: “true” ou “false”. Valor padrão: “false”.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --tuningLog.enabled=true
> ```

## tuningLog.saveEpAudio[¶](#tuninglog-saveepaudio "Link permanente para este título")

> **Descrição**: Indica se o áudio referente ao segmento de fala detectado pelo
> endpointer deve ser gravado. Gravação só acontece se o tuningLog também
> estiver habilitado.
>
> **Valores**: “true” ou “false”. Valor padrão: “true”.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --tuningLog.saveEpAudio=true
> ```

## tuningLog.saveInAudio[¶](#tuninglog-saveinaudio "Link permanente para este título")

> **Descrição**: Indica se o áudio de entrada deve ser gravado. Gravação só
> acontece se o tuningLog também estiver habilitado.
>
> **Valores**: “true” ou “false”. Valor padrão: “true”.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --tuningLog.saveInAudio=true
> ```

## tuningLog.sessionSampling[¶](#tuninglog-sessionsampling "Link permanente para este título")

> **Descrição**: Indica a porcentagem de sessões que deve ser registrada no tuning log.
>
> **Valores**: Número inteiro de 0 a 100. Valor padrão: 100.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --tuningLog.sessionSampling=100
> ```

## tuningLog.startDate[¶](#tuninglog-startdate "Link permanente para este título")

> **Descrição**: Data de início para registrar o tuning log.
>
> **Valores**: Data no formato YYYY-MM-DD. Exemplo: 2018-01-30.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --tuningLog.startDate=2018-01-30
> ```

## tuningLog.stopDate[¶](#tuninglog-stopdate "Link permanente para este título")

> **Descrição**: Data de término para registrar o tuning log.
>
> **Valores**: Data no formato YYYY-MM-DD. Exemplo: 2100-01-30.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --tuningLog.stopDate=2100-01-30
> ```
