---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/install_procedure/classifiers.html"
title: "Instalação dos classificadores — Documentação Reconhecimento de Fala 3.6.1"
---

# Instalação dos classificadores — Documentação Reconhecimento de Fala 3.6.1

# Instalação dos classificadores[¶](#instalacao-dos-classificadores "Link permanente para este título")

**1)** Docker e docker compose

> Caso não possua o docker instalado acesse: <https://docs.docker.com/engine/install/ubuntu/> para baixar o pacote de instalação.
>
> Caso não possua o docker compose acesse: <https://docs.docker.com/engine/install/ubuntu/>

**2)** Baixe os arquivos de instalação a partir da URL provida pelo CPQD;

> Exemplo de arquivo de instalação:
>
> > [`docker-compose.yml`](../../_downloads/3a0d531abdb18610c5b245185d93dd32/docker-compose.yml)

**3)** Subir os classificadores executando os comandos a seguir onde foi instalado o docker-compose.yml:

> docker-compose logs -f
>
> docker-compose up -d

**4)** Subir o ASR e usar os classificadores:

> Antes de subir o ASR configurar o server com os classificadores
>
> Editar o arquivo de configuração: config.yml
>
> > cd /opt/cpqd/asr/config/server/
> > vi config.yml

**5)** Habilitar os classificadores: onde <IP-CONFIG> considerar o IP do Servidor ASR desejado.

> asr.classifiers.gender.url: `http://<IP-CONFIG>:8082/v1/classifiers/`
>
> asr.classifiers.age.url: `http://<IP-CONFIG>:8083/v1/classifiers/`
>
> asr.classifiers.emotion.url: `http://<IP-CONFIG>:8081/v1/classifiers/`

**6)** Subir o ASR

> cd /opt/cpqd/asr/server/bin
>
> ./start-server
