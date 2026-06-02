---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/GRPC/GetEncoders.html"
title: "GetEncoders — Documentação Texto Fala 26.5.0"
---

# GetEncoders — Documentação Texto Fala 26.5.0

# GetEncoders[¶](#getencoders "Link permanente para este título")

Retorna uma lista de *encoders* disponíveis para serem usados na síntese.

```
rpc GetEncoders(GetEncodersRequest) returns (GetEncodersResponse);
```

A requisição desta função é uma mensagem **GetEncodersRequest** e não possui campos.

A resposta desta função é uma mensagem **GetEncodersResponse** e possui os seguintes campos:

encoders
:   [repeated EncoderInfo](messages.html#message-grpc-encoderinfo) Lista de objetos com as informações de cada *encoder* suportado.
