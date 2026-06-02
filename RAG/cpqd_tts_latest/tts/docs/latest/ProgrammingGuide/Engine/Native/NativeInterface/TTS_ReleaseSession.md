---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/TTS_ReleaseSession.html"
title: "TTS_ReleaseSession — Documentação Texto Fala 26.5.0"
---

# TTS_ReleaseSession — Documentação Texto Fala 26.5.0

# TTS\_ReleaseSession[¶](#tts-releasesession "Link permanente para este título")

Libera uma sessão de síntese e os recursos associados.
Quando uma sessão não é mais necessária, a aplicação deve invocar a função `TTS_ReleaseSession` para liberar os seus recursos associados.

```
TTS_RETURN TTS_ReleaseSession(TTS_HANDLE handle)
```

handle
:   Identificador da sessão

Essa função retorna um código de erro do tipo `TTS_RETURN`. Se o valor retornado for igual a zero (`TTS_OK`), a operação foi realizada com sucesso. Caso contrário, algum erro ocorreu durante a operação e o valor retornado corresponde a um dos códigos de erros descritos no [Apêndice I](../../../../Appendices/ErrorCodes.html#section-appendice3).

Aviso

Sessões devem ser liberadas sempre que não forem mais necessárias pela aplicação. O número de sessões simultâneas disponíveis é limitado e depende do que foi contratado pelo cliente. Num fluxo normal de uso, a aplicação deveria criar uma sessão, efetuar uma ou mais sínteses, e então liberá-la.
