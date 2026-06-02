---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/api_rest/access.html"
title: "Acesso — Documentação Reconhecimento de Fala 3.6.1"
---

# Acesso — Documentação Reconhecimento de Fala 3.6.1

# Acesso[¶](#acesso "Link permanente para este título")

A API ASR REST do servidor ASR utiliza o protocolo de comunicação [HTTP](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol) e a **porta padrão
8025**. Ela pode ser acessada através das URLs:

| Método | URL |
| --- | --- |
| recognize | http://{ip\_asr}:8025/asr/rest/v3/recognize |
| interpret | http://{ip\_asr}:8025/asr/rest/v3/interpret |

Onde `{ip_asr}` deve ser substituído pelo IP da máquina onde está
instalado o servidor ASR.

Aviso

O acesso à API ASR REST do Servidor ASR hospedada pelo CPQD e usada em testes
usa uma URL de acesso diferente e também um controle através de um token.
Entre em contato com o CPQD para maiores informações nesse caso.
