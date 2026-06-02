---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_LoadTemplate.html"
title: "TTS_LoadTemplate — Documentação Texto Fala 26.5.0"
---

# TTS_LoadTemplate — Documentação Texto Fala 26.5.0

# TTS\_LoadTemplate[¶](#tts-loadtemplate "Link permanente para este título")

Registra um template na biblioteca a partir de um arquivo. O nome do template é extraído do caminho do arquivo. Após o registro, o template poderá ser utilizado no processamento das mensagens.

```
TTS_RETURN TTS_LoadTemplate(const char *fileName)
```

fileName
:   Caminho do arquivo contendo o template.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
