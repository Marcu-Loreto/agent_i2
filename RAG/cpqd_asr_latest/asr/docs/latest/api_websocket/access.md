---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/api_websocket/access.html"
title: "Acesso — Documentação Reconhecimento de Fala 3.6.1"
---

# Acesso — Documentação Reconhecimento de Fala 3.6.1

# Acesso[¶](#acesso "Link permanente para este título")

A API ASR WebSocket do servidor ASR utiliza o protocolo de comunicação
[WebSocket](https://en.wikipedia.org/wiki/WebSocket) e a **porta padrão
8025**. Ela pode ser acessada através da URL:

```
ws://{ip_asr}:8025/asr/ws/v3/recognize
```

Onde `{ip_asr}` deve ser substituído pelo IP da máquina onde está instalado o
servidor ASR.

Aviso

O acesso à API ASR WebSocket hospedada pelo CPQD e usada em testes usa uma URL
de acesso diferente e também um controle através de um token. Entre em
contato com o CPQD para maiores informações nesse caso.
