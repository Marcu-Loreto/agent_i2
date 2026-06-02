---
source_url: "https://speechweb.cpqd.com.br/bio/docs/latest/source/index.html"
title: "CPQD Biometria de Voz — Documentação Biometria de Voz 4.1.0"
---

# CPQD Biometria de Voz — Documentação Biometria de Voz 4.1.0

# CPQD Biometria de Voz[¶](#cpqd-biometria-de-voz "Link permanente para este título")

O **CPQD Biometria de Voz** é uma solução que permite confirmar a identidade de uma pessoa através da sua voz. Informações relacionadas à identidade, como timbre e demais características vocais, são extraídas da fala e usadas na criação de assinaturas biométricas únicas e inerentes ao indivíduo. Com a biometria de voz, a autenticação do usuário é realizada de maneira rápida e simples, sem a necessidade de solicitar diversas informações pessoais. Com isso, a biometria pode ser utilizada de forma inteligente em diversas aplicações como controle de acesso, confirmação de transações digitais, e ajudar na prevenção e detecção de fraudes.

Desenvolvido no Brasil, o CPQD Biometria de Voz utiliza tecnologias avançadas, adaptadas para a realidade brasileira, contemplando suas variações regionais e culturais.

Introdução

* [Visão Geral](overview/index.html)
  + [Biometria de voz](overview/prod_overview.html)
  + [Funcionalidades](overview/features.html)
  + [Fatores Limitantes](overview/limit_factors.html)
  + [Limiar de aceitação](overview/acceptance_threshold.html)
  + [Ajuste de Limiar](overview/threshold_evaluation.html)
  + [Uso e Proteção de Dados](overview/lgpd.html)
    - [Dados pessoais e controles](overview/lgpd.html#dados-pessoais-e-controles)
    - [Sobre a Lei Geral de Proteção de Dados](overview/lgpd.html#sobre-a-lei-geral-de-protecao-de-dados)
* [Perguntas Frequentes](faq.html)
* [Release Notes](release_notes.html)
  + [*4.1.0, Janeiro 2026*](release_notes.html#janeiro-2026)
  + [*4.0.0, Agosto 2025*](release_notes.html#agosto-2025)
  + [Mudanças em versões anteriores](release_notes.html#mudancas-em-versoes-anteriores)

Guia de Integração

* [Autenticação via token](programming/token.html)
  + [POST /auth/token](programming/token.html#post-auth-token)
  + [POST /auth/check](programming/token.html#post-auth-check)
* [API REST](programming/rest/index.html)
* [API gRPC](programming/grpc/index.html)
* [API MRCP](programming/mrcp/index.html)
* [Conceitos](programming/conceitos.html)
  + [Cenários](programming/conceitos.html#cenarios)
  + [Modos de captura](programming/conceitos.html#modos-de-captura)
  + [Áudios e enunciados](programming/conceitos.html#audios-e-enunciados)
  + [Formato do áudio](programming/conceitos.html#formato-do-audio)
