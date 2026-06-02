---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/config_boot.html"
title: "Iniciar no boot da máquina — Documentação Reconhecimento de Fala 3.6.1"
---

# Iniciar no boot da máquina — Documentação Reconhecimento de Fala 3.6.1

# Iniciar no boot da máquina[¶](#iniciar-no-boot-da-maquina "Link permanente para este título")

O servidor ASR pode ser configurado através do [systemd](https://en.wikipedia.org/wiki/Systemd) para iniciar com a inicialização da
máquina (boot). Basta executar o comando:

```
sudo systemctl enable asr-server
```

Verifique a configuração realizada através do comando:

```
sudo systemctl status asr-server
```

O retorno mostra o campo **enabled** que é a indicação de que o serviço será
iniciado automaticamente com o boot.

> Loaded: loaded (/usr/lib/systemd/system/asr-server.service; **enabled**; vendor preset: disabled)

O exemplo seguinte mostra a resposta completa:

```
$ sudo systemctl status asr-server

● asr-server.service - Speech Recognition Server
   Loaded: loaded (/usr/lib/systemd/system/asr-server.service; enabled; vendor preset: disabled)
   Active: inactive (dead)
     Docs: https://speechweb.cpqd.com.br/asr/docs/latest
```

A inicialização com o boot da máquina pode ser desabilitada através do seguinte
comando:

```
sudo systemctl disable asr-server
```

O status do serviço fica então como:

> Loaded: loaded (/usr/lib/systemd/system/asr-server.service; **disabled**; vendor preset: disabled)
