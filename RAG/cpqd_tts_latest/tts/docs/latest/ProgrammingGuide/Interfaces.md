---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Interfaces.html"
title: "Interfaces de integração — Documentação Texto Fala 26.5.0"
---

# Interfaces de integração — Documentação Texto Fala 26.5.0

# Interfaces de integração[¶](#interfaces-de-integracao "Link permanente para este título")

O **Texto Fala** pode ser integrado de três formas: biblioteca dinâmica, servidor e MRCP.

## Biblioteca dinâmica[¶](#biblioteca-dinamica "Link permanente para este título")

Esta forma de integração permite que aplicações utilizem a biblioteca dinâmica (`libcpqdtts.so` ou `libcpqdtts.dll`) da *engine* do **Texto Fala**. A *engine* oferece uma [API C](Engine/Native/Index.html#section-nativeapi) que pode ser integrada em aplicações escritas em qualquer linguagem compatível. Como conveniência, também é disponibilizado um *wrapper* para [Java](Engine/Java/Index.html#section-javaapi) (via JNI).

Para mais detalhes sobre esta forma de integração, consulte a seção [Biblioteca dinâmica](Engine/Index.html#section-libraryapi)

## Servidor[¶](#servidor "Link permanente para este título")

A integração utilizando o servidor do **Texto Fala** permite que aplicações locais ou remotas utilizem o produto através das interfaces [REST](Rest/Index.html#section-restapi), [WebSocket](Websocket/Index.html#section-websocketapi) e [gRPC](GRPC/Index.html#section-grpcapi). Esta é a forma mais recomendada de utilizar o **Texto Fala**.

Além do servidor instalado localmente, existe a opção de usar o **Texto Fala** no modelo SaaS (*software as a service*). Para mais informações sobre a oferta SaaS, entre em contato com a equipe comercial ou o time de suporte técnico.

## MRCP[¶](#mrcp "Link permanente para este título")

A integração via **MRCP** (*Media Resource Control Protocol*) é forma padrão adotada pelo mercado de telefonia para integração de sistemas de síntese fala (*TTS*, de *Text-to-Speech*) e reconhecimento de fala (*ASR*, de *Automatic Speech Recognition*) com URAs (Unidades de Resposta Audível).

O CPQD oferece um servidor MRCP que pode integrar o **Texto Fala** e o [Reconhecimento de Fala](https://speechweb.cpqd.com.br/asr/docs), com suporte aos protocolos [MRCPv1](https://tools.ietf.org/html/rfc4463) e o [MRCPv2](https://tools.ietf.org/html/rfc6787). Para informações sobre a integração usando MRCP, consulte o [Manual do Servidor CPQD MRCP](https://speechweb.cpqd.com.br/mrcp/docs/latest/).
