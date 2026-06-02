---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/InterpretedListener/callback.html"
title: "callback — Documentação Texto Fala 26.5.0"
---

# callback — Documentação Texto Fala 26.5.0

# callback[¶](#callback "Link permanente para este título")

Método invocado quando no processamento da tag `say-as`.

```
public abstract String callback(String input, Object data)
```

input
:   Texto de entrada.

data
:   Objeto arbitrário fornecido pela aplicação na chamada de [registerInterpretation](../SynthesisEngine/registerInterpretation.html#java-synthesisengine-registerinterpretation).
