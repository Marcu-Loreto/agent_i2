---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_LoadTemplateFromString.html"
title: "TTS_LoadTemplateFromString — Documentação Texto Fala 26.5.0"
---

# TTS_LoadTemplateFromString — Documentação Texto Fala 26.5.0

# TTS\_LoadTemplateFromString[¶](#tts-loadtemplatefromstring "Link permanente para este título")

Carrega um template na biblioteca a partir de uma string. Após o registro, o template poderá ser utilizado no processamento das mensagens.

```
TTS_RETURN TTS_LoadTemplateFromString(const char *name, const char *content)
```

name
:   Nome do template a ser carregado. Esse nome será o mesmo utilizado na definição dos campos da mensagem.

content
:   Conteúdo do template.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
