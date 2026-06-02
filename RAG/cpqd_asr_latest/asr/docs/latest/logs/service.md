---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/logs/service.html"
title: "Log do serviço — Documentação Reconhecimento de Fala 3.6.1"
---

# Log do serviço — Documentação Reconhecimento de Fala 3.6.1

# Log do serviço[¶](#log-do-servico "Link permanente para este título")

Os logs do serviço Linux do ASR podem ser consultados através do comando:

```
sudo journalctl -u asr-server
```

O exemplo seguinte mostra os logs após o ASR ser iniciado:

```
$ sudo journalctl -u asr-server

-- Logs begin at Mon 2018-08-13 14:24:18 UTC, end at Mon 2018-08-13 14:29:20 UTC. --
Aug 13 14:29:11 10a9864aee40 systemd[1]: Started Speech Recognition Server.
Aug 13 14:29:11 10a9864aee40 systemd[1]: Starting Speech Recognition Server...
Aug 13 14:29:11 10a9864aee40 start-server[712]: Starting process asr-server...
```

Caso deseje seguir os logs continuamente, basta usar o comando:

```
sudo journalctl -u asr-server -f
```
