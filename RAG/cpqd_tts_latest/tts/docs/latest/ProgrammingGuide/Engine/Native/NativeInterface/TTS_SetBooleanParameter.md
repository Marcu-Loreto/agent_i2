---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_SetBooleanParameter.html"
title: "TTS_SetBooleanParameter — Documentação Texto Fala 26.5.0"
---

# TTS_SetBooleanParameter — Documentação Texto Fala 26.5.0

# TTS\_SetBooleanParameter[¶](#tts-setbooleanparameter "Link permanente para este título")

Define o valor de um parâmetro binário.

```
TTS_RETURN TTS_SetBooleanParameter( TTS_HANDLE handle, uint8_t pid, bool value )
```

handle
:   Identificador da sessão.

pid
:   Identificador do parâmetro. A lista de parâmetros válidos pode ser consultada no [Apêndice II – Parâmetros de configuração](../../../../Appendices/Parameters.html#section-appendice2).

value
:   Variável do tipo `bool` que contém o novo valor do parâmetro.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).

Aviso

Parâmetros de configuração alterados durante a execução do programa não serão salvos no arquivo de configuração.
