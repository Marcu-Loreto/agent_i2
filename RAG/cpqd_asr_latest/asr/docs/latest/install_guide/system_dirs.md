---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/system_dirs.html"
title: "Diretórios do sistema — Documentação Reconhecimento de Fala 3.6.1"
---

# Diretórios do sistema — Documentação Reconhecimento de Fala 3.6.1

# Diretórios do sistema[¶](#diretorios-do-sistema "Link permanente para este título")

A seguinte estrutura de diretórios é criada após a instalação do ASR:

Table 1 Diretórios da instalação do ASR[¶](#asr-dir-desc "Permalink to this table")

| Diretório | Descrição |
| --- | --- |
| /opt/cpqd/asr/config/engine | Configuração do motor de reconhecimento |
| /opt/cpqd/asr/config/server | Configuração do servidor de reconhecimento |
| /opt/cpqd/asr/engine | Software do motor de reconhecimento |
| /opt/cpqd/asr/server | Software do servidor de reconhecimento |
| /opt/cpqd/asr/lang | Pacotes do idioma |
| /opt/cpqd/asr/samples | Exemplos usados em testes (áudio, gramáticas, etc.) |
| /opt/cpqd/asr/tools | Ferramentas |

O ASR produz logs referentes ao motor e ao servidor de reconhecimento.
Esses logs são armazenados na seguinte estrutura:

Table 2 Estrutura de logs do ASR[¶](#asr-log-desc "Permalink to this table")

| Diretório | Descrição |
| --- | --- |
| /var/log/cpqd/asr/engine | Logs de funcionamento do motor de reconhecimento |
| /var/log/cpqd/asr/server | Logs de funcionamento do servidor de reconhecimento |
| /var/log/cpqd/asr/tuning | Logs de reconhecimento, usados para tuning de aplicações |
