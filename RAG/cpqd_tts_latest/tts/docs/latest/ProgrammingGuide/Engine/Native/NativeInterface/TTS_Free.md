---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_Free.html"
title: "TTS_Free — Documentação Texto Fala 26.5.0"
---

# TTS_Free — Documentação Texto Fala 26.5.0

# TTS\_Free[¶](#tts-free "Link permanente para este título")

Libera uma região memória alocada pelo **Texto Fala**.

```
TTS_RETURN TTS_Free(const void *ptr)
```

ptr
:   Ponteiro para o bloco de memória a ser desalocado. O bloco de memória em questão deve ter sido previamente retornado por uma das funções do *framework*.

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).
