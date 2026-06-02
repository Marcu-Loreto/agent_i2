---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/restart_server.html"
title: "Reiniciar servidor — Documentação Reconhecimento de Fala 3.6.1"
---

# Reiniciar servidor — Documentação Reconhecimento de Fala 3.6.1

# Reiniciar servidor[¶](#reiniciar-servidor "Link permanente para este título")

Execute o procedimento seguinte para reiniciar o servidor ASR. Se o
servidor estiver parado, ele será apenas iniciado.

**1) Abra um console na máquina onde foi instalado o servidor de ASR**

**2) Reinicie o servidor de ASR**

> Se o servidor de ASR está em execução, ele pode ser **reiniciado** através do comando:
>
> ```
> sudo systemctl restart asr-server
> ```

**3) Verifique o status do servidor de ASR**

> Verifique o status do servidor de ASR, executando o comando:
>
> ```
> sudo systemctl status asr-server
> ```
>
> O exemplo seguinte mostra o servidor de ASR em execução:
>
> ```
> $ sudo systemctl status asr-server
>
> ● asr-server.service - Speech Recognition Server
>    Loaded: loaded (/usr/lib/systemd/system/asr-server.service; disabled; vendor preset: disabled)
>    Active: active (running) since Thu 2018-04-12 13:11:26 UTC; 16s ago
>      Docs: https://speechweb.cpqd.com.br/asr/docs/latest
>  Main PID: 1380 (java)
>    CGroup: /docker/c4cbfc49230515553eced80d3bc4b229fe478b06aa0f3bd503cd1a3ed1cd53b3/system.slice/asr-server.service
>            └─1380 java -Xms128m -Xmx256m -XX:MaxDirectMemorySize=512m -XX:ErrorFile=/var/log/cpqd/asr/server/hs_err_pid%p.log -Dcpqd.asr.wrapper.file=/opt/cpqd/asr/config/server/asr-wrapper.properties -Dcpqd.sessionlog.config.fi...
>
> Apr 12 13:11:26 c4cbfc492305 systemd[1]: Started Speech Recognition Server.
> Apr 12 13:11:26 c4cbfc492305 systemd[1]: Starting Speech Recognition Server...
> Apr 12 13:11:26 c4cbfc492305 start-server[1380]: Starting process asr-server...
> ```

**4) Aguarde a inicialização do servidor de ASR**

> Aguarde o final da inicialização do servidor ASR, através do seguinte comando:
>
> ```
> cpqdasr-status
> ```
>
> O comando deve retornar apenas depois que o servidor estiver pronto para
> receber requisições.
>
> Aviso
>
> No caso de utilização de **reconhecimento com fala livre**, a inicialização
> do ASR pode levar alguns minutos (tipicamente menos de 5 minutos) e o
> retorno do comando acima será apresentado apenas quando ela finalizar.
>
> O resultado deve ser apresentado conforme mostrado abaixo, com as linhas
> mais importantes destacadas:
>
> ```
> $ cpqdasr-status
> Service Status: STARTED
>
> Health Check:
> {
>     "components": {
>        "asrEngine": {
>        "details": {
>        "licenseStatus": "ONLINE",
>        "version": "3.9.3"
>     },
>        "status": "UP"
>     },
>        "diskSpace": {
>           "details": {
>           "exists": true,
>           "free": 171307741184,
>           "threshold": 10485760,
>           "total": 269490393088
>          },
>           "status": "UP"
>        },
>        "grpcChannel": {
>        "status": "UP"
>        },
>        "licenseManager": {
>        "status": "UP"
>        },
>        "ping": {
>        "status": "UP"
>        }
>     },
>        "status": "UP"
>  }
> ```

**5) Verifique o log e confirme a inicialização do servidor de ASR**

> Aguarde a inicialização do servidor de ASR através do log, executando o
> comando seguinte e aguardando a mensagem `Server started`:
>
> ```
> tail -F /var/log/cpqd/asr/server/asr-server.log
> ```
>
> O exemplo seguinte mostra o servidor parando e iniciando:
>
> ```
> $ tail -F /var/log/cpqd/asr/server/asr-server.log
>
> WARN   [18-04-17 13:58:09.560] [Thread-11] b.c.c.a.s.AsrServerApplication [ ] Stopping ASR Server...
> WARN   [18-04-17 13:58:12.112] [Thread-11] b.c.c.a.s.AsrServerApplication [ ] ASR Server stopped
> WARN   [18-04-17 13:58:13.790] [main] b.c.c.a.s.AsrServerApplication [ ] Starting ASR Server...
> WARN   [18-04-17 13:58:13.794] [main] b.c.c.a.AsrEngine [ ] Loading ASR: /opt/cpqd/asr/engine/lib/libcpqd_asr.so, /opt/cpqd/asr/config/engine/engine.conf
> WARN   [18-04-17 13:58:20.086] [main] b.c.c.a.AsrEngine [ ] [0] ASR engine created (3.9.3)
> WARN   [18-04-17 13:58:20.087] [main] b.c.c.a.s.AsrServerApplication [ ] Server started after 6 secs
> ```
