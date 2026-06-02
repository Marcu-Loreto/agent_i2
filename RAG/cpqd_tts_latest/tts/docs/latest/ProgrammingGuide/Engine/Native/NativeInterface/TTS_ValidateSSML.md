---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_ValidateSSML.html"
title: "TTS_ValidateSSML — Documentação Texto Fala 26.5.0"
---

# TTS_ValidateSSML — Documentação Texto Fala 26.5.0

# TTS\_ValidateSSML[¶](#tts-validatessml "Link permanente para este título")

Verifica se um texto **SSML** é válido. Essa verificação é indicada caso hajam dúvidas no template construído com a mensagem processada.

```
TTS_RETURN TTS_ValidateSSML(const char *ssml)
```

ssml
:   Texto do SSML.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
