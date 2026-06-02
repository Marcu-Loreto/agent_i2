---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/GRPC/Index.html"
title: "gRPC — Documentação Texto Fala 26.5.0"
---

# gRPC — Documentação Texto Fala 26.5.0

# gRPC[¶](#grpc "Link permanente para este título")

* [Synthesize](Synthesize.html)
* [GetEncoders](GetEncoders.html)
* [GetVoices](GetVoices.html)
* [Mensagens](messages.html)

Assim como a interface [WebSocket](../Websocket/Index.html#section-websocketapi), a interface gRPC permite a integração do **Texto Fala** com baixo *overhead* de comunicação e suporta *streaming* do áudio resultante. Por padrão, esta interface é acessível através da porta **9091**.

A API é definida pelo arquivo [`SynthesizeService`](../../_downloads/4ebd433df5450c6aa5675b7bd83bf6da/SynthesizeService.proto), que é uma descrição das funções ofertadas no formato [protobuf](https://protobuf.dev/programming-guides/proto3/).

Métodos da API gRPC[¶](#id1 "Permalink to this table")

|  |  |
| --- | --- |
| **Função** | **Descrição** |
| [Synthesize](Synthesize.html#endpoint-grpc-synthesize) | Sintetiza o texto informado e retorna o áudio via *streaming*. |
| [GetEncoders](GetEncoders.html#endpoint-grpc-encoders) | Retorna uma lista de encoders disponíveis para serem usados na síntese. |
| [GetVoices](GetVoices.html#endpoint-grpc-voices) | Retorna uma lista de vozes disponíveis para serem usadas na síntese. |
