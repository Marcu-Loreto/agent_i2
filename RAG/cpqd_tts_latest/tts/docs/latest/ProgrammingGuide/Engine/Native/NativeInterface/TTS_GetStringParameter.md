---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_GetStringParameter.html"
title: "TTS_GetStringParameter — Documentação Texto Fala 26.5.0"
---

# TTS_GetStringParameter — Documentação Texto Fala 26.5.0

# TTS\_GetStringParameter[¶](#tts-getstringparameter "Link permanente para este título")

Retorna o valor de um parâmetro textual.

```
TTS_RETURN TTS_GetStringParameter( TTS_HANDLE handle, uint8_t pid,
    char *value, uint32_t length )
```

handle
:   Identificador da sessão.

pid
:   Identificador do parâmetro. A lista de parâmetros válidos pode ser consultada no [Apêndice II – Parâmetros de configuração](../../../../Appendices/Parameters.html#section-appendice2).

value
:   Ponteiro para uma variável do tipo `char` que receberá o valor do parâmetro.

length
:   Tamanho da região de memória apontada por `value`.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
