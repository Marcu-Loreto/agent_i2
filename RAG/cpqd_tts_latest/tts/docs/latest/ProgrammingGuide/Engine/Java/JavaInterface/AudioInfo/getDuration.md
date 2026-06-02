---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/AudioInfo/getDuration.html"
title: "getDuration — Documentação Texto Fala 26.5.0"
---

# getDuration — Documentação Texto Fala 26.5.0

# getDuration[¶](#getduration "Link permanente para este título")

Retorna a duração do áudio sintetizado em milissegundos.

```
public int getDuration()
```

Retorna um valor `int` indicando a duração em milissegundos (Duration = Length / (BitsPerSample / 8 \* Channels \* SampleRate / 1000)).
