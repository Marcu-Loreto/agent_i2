---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_GetBooleanParameter.html"
title: "TTS_GetBooleanParameter — Documentação Texto Fala 26.5.0"
---

# TTS_GetBooleanParameter — Documentação Texto Fala 26.5.0

# TTS\_GetBooleanParameter[¶](#tts-getbooleanparameter "Link permanente para este título")

Retorna o valor de um parâmetro binário.

```
TTS_RETURN TTS_GetBooleanParameter( TTS_HANDLE handle, uint8_t pid,
    uint8_t *value )
```

handle
:   Identificador da sessão.

pid
:   Identificador do parâmetro. A lista de parâmetros válidos pode ser consultada no [Apêndice II – Parâmetros de configuração](../../../../Appendices/Parameters.html#section-appendice2).

value
:   Ponteiro para a variável do tipo `uint8_t` que receberá o valor do parâmetro. O valor pode ser 0 (`false`) ou 1 (`true`).

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
