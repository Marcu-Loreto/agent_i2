---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Rest/Methods/IndexV1.html"
title: "Versão 1 — Documentação Texto Fala 26.5.0"
---

# Versão 1 — Documentação Texto Fala 26.5.0

# Versão 1[¶](#versao-1 "Link permanente para este título")

* [Synthesize](RestTextToSpeechV1.html)
* [Download](RestDownloadV1.html)

A versão 1 da API REST contém métodos básicos que permitem realizar uma síntese de fala, onde um arquivo de áudio é gerado do lado do servidor e mantido em *cache* durante um tempo determinado. O arquivo fica disponível para *download* e é removido automaticamente após o vencimento do tempo.

|  |  |
| --- | --- |
| **Endpoint** | **Resumo** |
| [/tts/rest/v1/textToSpeech](RestTextToSpeechV1.html#messages-rest-v1-texttospeech) | Converte texto em fala usando o método HTTP GET. |
| [/tts/rest/v1/download](RestDownloadV1.html#messages-rest-v1-download) | Realiza o download do arquivo de áudio. |
