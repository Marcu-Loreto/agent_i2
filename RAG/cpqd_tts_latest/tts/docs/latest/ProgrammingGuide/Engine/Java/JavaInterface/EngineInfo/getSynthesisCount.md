---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/EngineInfo/getSynthesisCount.html"
title: "getSynthesisCount — Documentação Texto Fala 26.5.0"
---

# getSynthesisCount — Documentação Texto Fala 26.5.0

# getSynthesisCount[¶](#getsynthesiscount "Link permanente para este título")

Retorna o número sínteses de fala efetuadas até o momento. A contagem é reiniciada quando o produto é inicializado.

Esse valor considera todas as sessões; para saber o valor por sessão, consulte o método [getSynthesisCount](../SessionInfo/getSynthesisCount.html#java-sessioninfo-getsynthesiscount) da classe [SessionInfo](../SessionInfo/Index.html#java-sessioninfo).

```
public long getSynthesisCount()
```

Retorna um valor `long` indicando o número sínteses de fala efetuadas.
