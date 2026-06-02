---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/EngineInfo/getSynthesisTime.html"
title: "getSynthesisTime — Documentação Texto Fala 26.5.0"
---

# getSynthesisTime — Documentação Texto Fala 26.5.0

# getSynthesisTime[¶](#getsynthesistime "Link permanente para este título")

Retorna o número de milisegundos de áudio produzidos até o momento. A contagem é reiniciada quando o produto é inicializado.

Esse valor considera todas as sessões; para saber o valor por sessão, consulte o método [getSynthesisTime](../SessionInfo/getSynthesisTime.html#java-sessioninfo-getsynthesistime) da classe [SessionInfo](../SessionInfo/Index.html#java-sessioninfo).

```
public long getSynthesisCount()
```

Retorna um valor `long` indicando o número de milisegundos de áudio produzidos.
