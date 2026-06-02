---
source_url: "https://speechweb.cpqd.com.br/trd/docs/3.13.0/install_guide/requirements.html"
title: "Requisitos para instalação — Documentação Transcrição de Diálogos 3.13.0"
---

# Requisitos para instalação — Documentação Transcrição de Diálogos 3.13.0

# Requisitos para instalação[¶](#requisitos-para-instalacao "Link permanente para este título")

Antes de instalar o TRD, certifique-se de que atende os requisitos apresentados nesta seção.

## Sistema operacional[¶](#sistema-operacional "Link permanente para este título")

> Deve ser usado sistema operacional CentOS 7.8, 64 bits.

## Docker[¶](#docker "Link permanente para este título")

> Os serviços são fornecidos em imagens docker, é necessário possuir o docker instalado. Siga as instruções para instalação do [docker](https://docs.docker.com/engine/install/centos/).
> Certifique-se de instalar o docker-compose-plugin.

## Processador[¶](#processador "Link permanente para este título")

Recomendamos processadores da plataforma Intel Xeon ou família Core (5ª geração ou superior).
Também é necessário o suporte a instruções [AVX](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions#CPUs_with_AVX).

## Maquina de referência[¶](#maquina-de-referencia "Link permanente para este título")

Para o Nó de Controle, recomenda-se a configuração:

> * 4 vCPU; 16 GB RAM; 50 GB HD para instalação da aplicação e 500 GB HD como disco de trabalho (Banco de Dados).

Para as máquinas de Processamento, recomenda-se:

> * 4 vCPU; 16 GB RAM; 50 GB HD para instalação da aplicação.

Esse ambiente de referência é capaz de processar em média 16.000 minutos de áudio por dia.

Nota

O desempenho citado acima é apenas uma referência com base em testes realizados internamente no CPQD.
Alguns fatores: como modelo do processador, velocidade da memória, características do áudio de entrada e o formato do áudio podem afetar o desempenho.

Para recursos adicionais como por exemplo: serviço de restauração de pontuação, classificadores de fala, o desempenho e os recursos necessários podem variar, consulte o CPQD para mais detalhes.

## Disco[¶](#disco "Link permanente para este título")

> O tamanho do disco de *trabalho* da maquina do nó de controle vai depender do volume a ser processado e o tempo de retenção dos arquivos e transcrições no servidor.
> O tempo de retenção padrão é de 5 dias.
