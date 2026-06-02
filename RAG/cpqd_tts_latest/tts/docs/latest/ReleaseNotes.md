---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ReleaseNotes.html"
title: "Release Notes — Documentação Texto Fala 26.5.0"
---

# Release Notes — Documentação Texto Fala 26.5.0

# Release Notes[¶](#release-notes "Link permanente para este título")

Nota

A partir desta versão, o produto passa a utilizar um novo padrão de versionamento baseado na data de lançamento, no formato:
**Ano.Mês.Revisão**

Exemplo:

* Versões anteriores: `4.12.0`, `4.12.1`
* Novo padrão: `26.5.0` (referente a Maio de 2026)

Este novo modelo tem como objetivo facilitar a identificação da periodicidade das releases e seu alinhamento com o ciclo de entregas do produto.

Não existe correspondência numérica direta ou compatibilidade sequencial entre o modelo antigo e o novo padrão de versionamento.

## Componentes do produto Texto Fala 26.5.0[¶](#componentes-do-produto-texto-fala-26-5-0 "Link permanente para este título")

Versões dos componentes de *software*:

|  |  |
| --- | --- |
| **Componente** | **Versão** |
| [Engine](Overview/Architecture.html#section-engine) | 4.11.2 |
| [Servidor](Overview/Architecture.html#section-server) | 4.1.1 |
| [MRCP](ProgrammingGuide/MRCP/Index.html#section-interfacemrcp) | 1.1.5 |

Versões das vozes:

|  |  |  |
| --- | --- | --- |
| **Voz** | **Normal** | **Interrogativa** |
| Adriana | 8.0 | 3.0 |
| Carlos | 5.0 | 2.0 |
| Carlos\_natural | 1.0 | 1.0 |
| Rosana | 4.0 |  |
| Melissa | 1.0 |  |
| Paola | 5.0 | 1.0 |
| Alejandro | 1.0 | 1.0 |

## Mudanças na versão 26.5[¶](#mudancas-na-versao-26-5 "Link permanente para este título")

Engine
:   * Correção de defeito;
    * **[4.11.1]** Correção no carregamento de vozes customizadas;
    * **[4.11.2]** Correção envolvendo inclusão de espaço de concatenação entre as palavras zero e real para a correta vocalização de R$0,00

Servidor
:   * Correções de vulnerabilidade de software;
    * **[4.0.4]** Correções de vulnerabilidade de software;
    * **[4.1.0]** Inclui a chamada do parâmetro **use-streaming** para integrar com o MRCP.
    * **[4.1.1]** Inclusão do envio de CDRs (bilhetagem) para operação SaaS no TTS Server.

MRCP
:   * Atualização da integração MRCP para MRCP gRPC;
    * **[1.0.2]** Correção no controle do cache de token para operação SaaS (ASR e TTS);
    * **[1.1.3]** Suporte ao parâmetro **use-streaming** e atualização da biblioteca gRPC para versão 1.69.0.
    * **[1.1.4]** Correção de configuração de Network timeout para TTS.
    * **[1.1.5]** Correção do memory leak no plugin do TTS-MRCP-gPRC;
      :   Atualização da biblioteca gRPC para versão 1.74.1 em todos os plugins.

**Todas as versões possuem pacote de atualização para Linux.**

Último pacote de atualização para Windows 4.12.6

> | **Componente** | **Versão** |
> | --- | --- |
> | [Engine](Overview/Architecture.html#section-engine) | 4.11.1 |
> | [Servidor](Overview/Architecture.html#section-server) | 4.1.0 |
> | [MRCP](ProgrammingGuide/MRCP/Index.html#section-interfacemrcp) | 1.1.5 |

Caso de necessite de um pacote de atualização para Windows mais recente, realize sua solicitação ao suporte.

## Mudanças em versões anteriores[¶](#mudancas-em-versoes-anteriores "Link permanente para este título")

Para mais detalhes sobre as mudanças em versões anteriores do produto, consulte o *release notes* da versão desejada:

* [Texto Fala 4.12](https://speechweb.cpqd.com.br/tts/docs/4.12/ReleaseNotes.html)
* [Texto Fala 4.11](https://speechweb.cpqd.com.br/tts/docs/4.11/ReleaseNotes.html)
* [Texto Fala 4.10](https://speechweb.cpqd.com.br/tts/docs/4.10/ReleaseNotes.html)
* [Texto Fala 4.9](https://speechweb.cpqd.com.br/tts/docs/4.9/ReleaseNotes.html)
* [Texto Fala 4.8](https://speechweb.cpqd.com.br/tts/docs/4.8/ReleaseNotes.html)
* [Texto Fala 4.7](https://speechweb.cpqd.com.br/tts/docs/4.7/ReleaseNotes.html)
* [Texto Fala 4.6](https://speechweb.cpqd.com.br/tts/docs/4.6/ReleaseNotes.html)

## Interfaces de integração[¶](#interfaces-de-integracao "Link permanente para este título")

O **Texto Fala** pode ser integrado em aplicações em diversas linguagens ou protocolos. Consulte a seção [Interfaces de integração](ProgrammingGuide/Interfaces.html#section-interfaces) para maiores detalhes.

## Ambientes Homologados[¶](#ambientes-homologados "Link permanente para este título")

A relação dos ambientes oficialmente suportados pelo **Texto Fala** pode ser conferida na seção [Requisitos de sistema](InstallationGuide/Requirements.html#section-requirements).
