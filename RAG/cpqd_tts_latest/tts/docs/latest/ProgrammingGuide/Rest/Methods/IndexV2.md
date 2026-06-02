---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Rest/Methods/IndexV2.html"
title: "Versão 2 — Documentação Texto Fala 26.5.0"
---

# Versão 2 — Documentação Texto Fala 26.5.0

# Versão 2[¶](#versao-2 "Link permanente para este título")

* [EngineInfo](RestEngineInfo.html)
* [Encoders](RestEncoders.html)
* [Voices](RestVoices.html)
* [Synthesize](RestSynthesize.html)
* [Synthesize (GET)](RestSynthesizeGet.html)
* [Synthesize SSML](RestSynthesizeSSML.html)

A versão 2 da API REST contém métodos que realizam a síntese de fala utilizando *streaming*. Isso significa que o áudio começa a ser entregue à aplicação assim que o processo de síntese é iniciado. O *stream* de áudio já pode então ser reproduzido, mesmo antes do áudio ser totalmente sintetizado.

Além disso, a versão 2 oferece métodos de apoio que permitem consultar os *encoders* e vozes disponiveis, facilitando a criação de aplicações.

|  |  |
| --- | --- |
| **Endpoint** | **Resumo** |
| [/tts/rest/v2/engineInfo](RestEngineInfo.html#messages-rest-v2-engineinfo) | Obtém informações sobre o **Texto Fala**. |
| [/tts/rest/v2/encoders](RestEncoders.html#messages-rest-v2-encoders) | Obtém a relação dos *encoders* de áudio disponíveis. |
| [/tts/rest/v2/voices](RestVoices.html#messages-rest-v2-voices) | Obtém a relação das vozes disponíveis. |
| [/tts/rest/v2/synthesize](RestSynthesize.html#messages-rest-v2-synthesize) `(POST)` | Converte texto em fala usando o método HTTP POST. |
| [/tts/rest/v2/synthesize](RestSynthesizeGet.html#messages-rest-v2-synthesize-get) `(GET)` | Converte texto em fala usando o método HTTP GET. |
| [/tts/rest/v2/synthesize/ssml](RestSynthesizeSSML.html#messages-rest-v2-synthesize-ssml) | Converte documento SSML em fala usando o método HTTP POST. |

Nota

Para oferecer maior eficiência, os endpoints de síntese executam síntese via streaming, ou seja, entregam a fala sintetizada na medida em que é gerada.
Dessa forma, áudio recebido em formato `RIFF WAVE` (encoders cujo nome inicia com **wav**) podem não reproduzir corretamente em alguns players específicos, já que esse não é um formato projetado para streaming de áudio.
Caso perceba problemas na reprodução, utilize o formato `PCM Linear`, que é a versão sem cabeçalho do **WAV**, ou outro de sua preferência.
