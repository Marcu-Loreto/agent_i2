---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_UnloadPlugin.html"
title: "TTS_UnloadPlugin — Documentação Texto Fala 26.5.0"
---

# TTS_UnloadPlugin — Documentação Texto Fala 26.5.0

# TTS\_UnloadPlugin[¶](#tts-unloadplugin "Link permanente para este título")

Descarrega um plugin.

```
TTS_RETURN TTS_UnloadPlugin( const char *pluginName )
```

fileName
:   Nome do plugin a ser descarregado.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
