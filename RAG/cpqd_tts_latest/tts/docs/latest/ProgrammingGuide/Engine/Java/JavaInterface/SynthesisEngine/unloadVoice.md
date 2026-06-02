---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/unloadVoice.html"
title: "unloadVoice — Documentação Texto Fala 26.5.0"
---

# unloadVoice — Documentação Texto Fala 26.5.0

# unloadVoice[¶](#unloadvoice "Link permanente para este título")

Descarrega uma voz. Ao descarregar uma voz, todos os seus recursos associados são liberados. No caso de vozes `highquality`, descarregar a voz é especialmente útil para liberar memória.

Note que a partir do momento em que este método é invocado, a voz indicada não estará mais disponível para síntese, a menos que seja carregada novamente.

```
public void unloadVoice(String name) throws SynthesisException
```

voiceName
:   Nome da voz a ser liberada. Consulte o método [loadVoice](loadVoice.html#java-synthesisengine-loadvoice) para maiores detalhes.
