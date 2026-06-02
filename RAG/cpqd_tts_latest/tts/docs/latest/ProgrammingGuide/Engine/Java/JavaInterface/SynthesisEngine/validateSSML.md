---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/validateSSML.html"
title: "validateSSML — Documentação Texto Fala 26.5.0"
---

# validateSSML — Documentação Texto Fala 26.5.0

# validateSSML[¶](#validatessml "Link permanente para este título")

Verifica se um texto **SSML** é válido. Essa verificação é indicada caso hajam dúvidas no template construído com a mensagem processada.

```
public void validateSSML( String ssml ) throws SynthesisException
```

ssml
:   Texto do SSML.

Caso o SSML não seja válido, uma exceção será retornada.
