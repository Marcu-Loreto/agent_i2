---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/InstallationGuide/Requirements.html"
title: "Requisitos de sistema — Documentação Texto Fala 26.5.0"
---

# Requisitos de sistema — Documentação Texto Fala 26.5.0

# Requisitos de sistema[¶](#requisitos-de-sistema "Link permanente para este título")

A configuração do *hardware* necessário para executar o **Texto Fala** depende de alguns fatores, como:

* Quantidade de sessões/canais de síntese
* Quantidade de vozes carregadas ao mesmo tempo
* Tecnologia de síntese utilizada (veja a seção [Módulo de síntese](../Overview/Architecture.html#section-synthesismodule) para mais detalhes)

Em geral, o requisito de memória aumenta na medida em que mais vozes são utilizadas ao mesmo tempo. Já o requisito de poder computacional varia segundo a tecnologia adotada e aumenta na medida em que mais sessões/canais de síntese precisam estar disponíveis.

## Ambiente de referência[¶](#ambiente-de-referencia "Link permanente para este título")

Segue abaixo o requisito de hardware de uma máquina virtual com 100 sessões/canais e produzir fala em tempo real.

* Dois núcleos Intel Xeon CPU E5-2676 v3 @ 2.40GHz
* 2GB de espaço em disco
* 1GB de Memória

Adicionalmente, temos a configuração para cada voze *high-quality*:

| Nome da Voz | Idioma | Memória/Disco |
| --- | --- | --- |
| Adriana | Português | 2GB |
| Adriana-Interrogativa | Português | 1GB |
| Alejandro | Espanhol | 2GB |
| Alejandro-Interrogativa | Espanhol | 2GB |
| Carlos | Português | 2GB |
| Carlos-Interrogativa | Português | 1GB |
| Melissa | Inglês | 2GB |
| Paola | Espanhol | 2GB |
| Paola-Interrogativa | Espanhol | 1,5GB |
| Rosana | Português | 2GB |

## Ambientes suportados[¶](#ambientes-suportados "Link permanente para este título")

O **Texto Fala** é homologado para uma série de combinações de plataforma e sistema operacional. Segue abaixo a lista de ambientes suportados:

| Sistema operacional | Versões | Arquitetura |
| --- | --- | --- |
| Microsoft Windows | * Windows 7 ou superior * Windows Server 2008 ou superior | x86\_64 (64-bits) |
| GNU/Linux | * Ubuntu 22.04 LTS | x86\_64 (64-bits) |

Aviso

* A quantidade de memória RAM requerida, bem como espaço em disco, varia com a quantidade de vozes desejadas na instalação.
