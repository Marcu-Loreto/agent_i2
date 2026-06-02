---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/get_started/prod_overview.html"
title: "Visão geral do produto — Documentação Reconhecimento de Fala 3.6.1"
---

# Visão geral do produto — Documentação Reconhecimento de Fala 3.6.1

# Visão geral do produto[¶](#visao-geral-do-produto "Link permanente para este título")

O ASR foi construído seguindo o paradigma cliente/servidor
([Fig. 4](#figure-asr-integration)), com uma camada que oferece as interfaces
WebSocket e REST, que permitem que as aplicações do cliente tenham acesso aos
recursos de reconhecimento de fala. Para aplicações de telefonia com [URA](https://en.wikipedia.org/wiki/Interactive_voice_response), também pode ser
usada a interface padronizada [MRCP](https://en.wikipedia.org/wiki/Media_Resource_Control_Protocol).

![../_images/integration.png](../_images/integration.png)

Fig. 4 Integração com ASR.[¶](#id1 "Permalink to this image")

![../_images/api_integration.png](../_images/api_integration.png)

Fig. 5 Integração ASR Cloud.[¶](#id2 "Permalink to this image")

Para facilitar o desenvolvimento de aplicações, são disponibilizadas algumas
bibliotecas cliente que simplificam o processo de integração com o ASR.

O **modelo acústico** deve ser escolhido no ASR de acordo com o idioma e a
taxa de amostragem do áudio de entrada.

As **gramáticas específicas** para a aplicação podem ser criadas pelo próprio
desenvolvedor, com a ajuda de ferramentas oferecidas pelo ASR. Se a
aplicação utiliza as **gramáticas builtin** definidas na [especificação](https://www.w3.org/TR/voicexml20/#dmlABuiltins), elas podem ser instaladas e
usadas no reconhecimento. Veja mais sobre o uso de gramáticas em [Guia do Usuário](../user_guide/index.html#user-guide).

Se a aplicação precisa reconhecer fala espontânea, um **modelo para fala livre**
deve ser usado de acordo com o idioma adotado. Normalmente, o modelo usado é
de contexto geral, podendo ser usado em qualquer aplicação.
