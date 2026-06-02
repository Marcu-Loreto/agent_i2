---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/GRPC/GetVoices.html"
title: "GetVoices — Documentação Texto Fala 26.5.0"
---

# GetVoices — Documentação Texto Fala 26.5.0

# GetVoices[¶](#getvoices "Link permanente para este título")

Retorna uma lista de vozes disponíveis para serem usadas na síntese.

```
rpc GetVoices(GetVoicesRequest) returns (GetVoicesResponse);
```

A requisição desta função é uma mensagem **GetVoicesRequest** e não possui campos.

A resposta desta função é uma mensagem **GetVoicesResponse** e possui os seguintes campos:

voices
:   [repeated VoiceInfo](messages.html#message-grpc-voiceinfo) Lista de objetos com as informações de cada voz disponível.
