---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisSession/release.html"
title: "release — Documentação Texto Fala 26.5.0"
---

# release — Documentação Texto Fala 26.5.0

# release[¶](#release "Link permanente para este título")

Libera uma sessão de síntese e os recursos associados.

```
public void release() throws SynthesisException
```

Aviso

Sessões devem ser liberadas sempre que não forem mais necessárias pela aplicação. O número de sessões simultâneas disponíveis é limitado e depende do que foi contratado pelo cliente. Num fluxo normal de uso, a aplicação deveria criar uma sessão, efetuar uma ou mais sínteses, e então libera-la.
