---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_UnloadTemplate.html"
title: "TTS_UnloadTemplate — Documentação Texto Fala 26.5.0"
---

# TTS_UnloadTemplate — Documentação Texto Fala 26.5.0

# TTS\_UnloadTemplate[¶](#tts-unloadtemplate "Link permanente para este título")

Descarrega um template. Ao descarregar um template, todos os seus recursos associados são liberados.

Note que a partir do momento em que esta função é invocada, as mensagens que utilizam o template indicado não serão processadas, a menos que ele seja carregado novamente.

```
TTS_RETURN TTS_UnloadTemplate(const char *name)
```

name
:   Nome do template a ser descarregado.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
