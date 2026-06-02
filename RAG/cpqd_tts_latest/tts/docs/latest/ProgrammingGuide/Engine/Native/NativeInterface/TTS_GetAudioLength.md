---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_GetAudioLength.html"
title: "TTS_GetAudioLength — Documentação Texto Fala 26.5.0"
---

# TTS_GetAudioLength — Documentação Texto Fala 26.5.0

# TTS\_GetAudioLength[¶](#tts-getaudiolength "Link permanente para este título")

Informa a quantidade de memória necessária para armazenar o áudio contido na sessão.

```
TTS_RETURN TTS_GetAudioLength(TTS_HANDLE handle, uint32_t *length)
```

handle
:   Identificador da sessão.

length
:   Ponteiro para uma variável `uint32_t` que receberá o tamanho em *bytes*.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
