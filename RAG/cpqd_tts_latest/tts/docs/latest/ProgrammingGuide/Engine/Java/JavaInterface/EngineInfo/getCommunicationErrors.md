---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/EngineInfo/getCommunicationErrors.html"
title: "getCommunicationErrors — Documentação Texto Fala 26.5.0"
---

# getCommunicationErrors — Documentação Texto Fala 26.5.0

# getCommunicationErrors[¶](#getcommunicationerrors "Link permanente para este título")

Retorna o número de erros de comunicação com o servidor de licença. O valor retornado será maior que zero apenas se o modo de operação atual for **OFFLINE** ou **BLOCKED**.

```
public int getCommunicationErrors()
```

Retorna um valor `int` indicando o número de erros de comunicação.
