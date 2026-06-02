---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/EngineInfo/getRemainingTime.html"
title: "getRemainingTime — Documentação Texto Fala 26.5.0"
---

# getRemainingTime — Documentação Texto Fala 26.5.0

# getRemainingTime[¶](#getremainingtime "Link permanente para este título")

Retorna o tempo restante de funcionamento, em milisegundos, até que o produto seja bloqueado. Consulte o método [getOperationState](getOperationState.html#java-engineinfo-getoperationstate) para mais detalhes.

No modo de operação **ONLINE** esse tempo permanece fixo. Caso o modo de operação seja **OFFLINE**, o tempo decrementará até que a comunicação com o servidor de licenças seja restabelecida. No modo de operação **BLOCKED** o valor será sempre zero.

```
public long getRemainingTime()
```

Retorna um valor `long` indicando o tempo até o bloqueio do produto.
