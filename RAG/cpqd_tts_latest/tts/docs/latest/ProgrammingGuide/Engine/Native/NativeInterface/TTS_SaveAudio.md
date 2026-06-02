---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_SaveAudio.html"
title: "TTS_SaveAudio — Documentação Texto Fala 26.5.0"
---

# TTS_SaveAudio — Documentação Texto Fala 26.5.0

# TTS\_SaveAudio[¶](#tts-saveaudio "Link permanente para este título")

Salva o áudio contido na sessão em um arquivo em disco.

```
TTS_RETURN TTS_SaveAudio( TTS_HANDLE handle, const char *fileName )
```

handle
:   Identificador da sessão.

fileName
:   Caminho e nome do arquivo que será criado.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
