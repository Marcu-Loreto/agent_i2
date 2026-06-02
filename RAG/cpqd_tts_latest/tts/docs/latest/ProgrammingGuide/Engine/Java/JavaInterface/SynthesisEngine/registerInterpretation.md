---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/registerInterpretation.html"
title: "registerInterpretation — Documentação Texto Fala 26.5.0"
---

# registerInterpretation — Documentação Texto Fala 26.5.0

# registerInterpretation[¶](#registerinterpretation "Link permanente para este título")

O registro de callbacks, independente do mecanismo de templates, permite que um usuário do **Texto Fala** crie métodos que serão executadas através da tag `say-as` do **SSML**.
Dessa forma, o usuário pode processar o texto utilizando métodos da aplicação, ao invés de métodos internos do interpretador **SSML**.

```
public void registerInterpretation( InterpretedListener listener )
            throws SynthesisException
```

listener
:   Objeto [InterpretedListener](../InterpretedListener/Index.html#java-interpretedlistener) que será chamado no processamento da tag `say-as`.
