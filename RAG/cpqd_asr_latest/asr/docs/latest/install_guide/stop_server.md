---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/stop_server.html"
title: "Parar servidor — Documentação Reconhecimento de Fala 3.6.1"
---

# Parar servidor — Documentação Reconhecimento de Fala 3.6.1

# Parar servidor[¶](#parar-servidor "Link permanente para este título")

Execute o procedimento seguinte para finalizar a execução do servidor ASR.

**1) Abra um console na máquina onde foi instalado o servidor de ASR**

**2) Pare o servidor de ASR**

> Pare o servidor de ASR através do comando:
>
> ```
> sudo systemctl stop asr-server
> ```

**3) Verifique o status do servidor de ASR**

> Verifique o status do servidor de ASR através do comando:
>
> ```
> sudo systemctl status asr-server
> ```
>
> Veja o exemplo seguinte:
>
> ```
> $ sudo systemctl status asr-server
>
> ● asr-server.service - Speech Recognition Server
>    Loaded: loaded (/usr/lib/systemd/system/asr-server.service; disabled; vendor preset: disabled)
>    Active: inactive (dead)
>      Docs: https://speechweb.cpqd.com.br/asr/docs/latest
>
> Apr 12 13:11:26 c4cbfc492305 systemd[1]: Started Speech Recognition Server.
> Apr 12 13:11:26 c4cbfc492305 systemd[1]: Starting Speech Recognition Server...
> Apr 12 13:11:26 c4cbfc492305 start-server[1380]: Starting process asr-server...
> Apr 12 13:32:38 c4cbfc492305 systemd[1]: Stopping Speech Recognition Server...
> Apr 12 13:32:39 c4cbfc492305 start-server[1380]: LOGGER NOT INITIALIZED:
> Apr 12 13:32:39 c4cbfc492305 start-server[1380]: [SLL] SLL_3 - 908
> Apr 12 13:32:39 c4cbfc492305 systemd[1]: Stopped Speech Recognition Server.
> ```
