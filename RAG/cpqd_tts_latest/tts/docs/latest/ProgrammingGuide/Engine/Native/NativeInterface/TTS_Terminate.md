---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_Terminate.html"
title: "TTS_Terminate — Documentação Texto Fala 26.5.0"
---

# TTS_Terminate — Documentação Texto Fala 26.5.0

# TTS\_Terminate[¶](#tts-terminate "Link permanente para este título")

Libera todos os recursos alocados pelo **Texto Fala**. Após invocar essa função, a aplicação precisará invocar a função `TTS_Initialize` para poder utilizar o TTS novamente.

```
TTS_RETURN TTS_Terminate()
```

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
