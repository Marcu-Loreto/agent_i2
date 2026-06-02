---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisSession/getAudio.html"
title: "getAudio — Documentação Texto Fala 26.5.0"
---

# getAudio — Documentação Texto Fala 26.5.0

# getAudio[¶](#getaudio "Link permanente para este título")

Retorna uma cópia do áudio contido na sessão. É possível copiar todo o áudio ou especificar o intervalo a ser copiado.

```
public byte[] getAudio() throws SynthesisException

public byte[] getAudio( int offset, int length ) throws SynthesisException
```

offset
:   Posição, em bytes, a partir da qual a cópia deve começar. Essa posição está em relação ao buffer interno da sessão, variando de 0 até a quantidade máxima de bytes (retornada por [getLength](../AudioInfo/getLength.html#java-audioinfo-getlength)).

length
:   Quantidade de bytes a serem copiados.

O método retorna um vetor de `bytes` contendo as amostras de áudio.
