---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_UnloadVoice.html"
title: "TTS_UnloadVoice — Documentação Texto Fala 26.5.0"
---

# TTS_UnloadVoice — Documentação Texto Fala 26.5.0

# TTS\_UnloadVoice[¶](#tts-unloadvoice "Link permanente para este título")

Descarrega uma voz. Ao descarregar uma voz, todos os seus recursos associados são liberados. No caso de vozes `highquality`, descarregar a voz é especialmente útil para liberar memória.

Note que a partir do momento em que esta função é invocada, a voz indicada não estará mais disponível para síntese, a menos que seja carregada novamente.

```
TTS_RETURN TTS_UnloadVoice(const char *voiceName)
```

voiceName
:   Nome da voz a ser liberada. Consulte a função [TTS\_LoadVoice](TTS_LoadVoice.html#section-tts-loadvoice) para maiores detalhes.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
