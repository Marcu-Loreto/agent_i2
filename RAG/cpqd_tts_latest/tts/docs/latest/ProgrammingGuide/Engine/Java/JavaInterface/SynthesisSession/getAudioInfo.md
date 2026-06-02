---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisSession/getAudioInfo.html"
title: "getAudioInfo — Documentação Texto Fala 26.5.0"
---

# getAudioInfo — Documentação Texto Fala 26.5.0

# getAudioInfo[¶](#getaudioinfo "Link permanente para este título")

Retorna detalhes sobre o áudio gerado pela última chamada de [textToSpeech](textToSpeech.html#java-synthesissession-texttospeech) ou [textToSpeechStream](textToSpeechStream.html#java-synthesissession-texttospeechstream).

```
public AudioInfo getAudioInfo() throws SynthesisException
```

O método retorna um objeto [AudioInfo](../AudioInfo/Index.html#java-audioinfo) contendo os detalhes do áudio.
