---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/install_info.html"
title: "Verificar instalação — Documentação Reconhecimento de Fala 3.6.1"
---

# Verificar instalação — Documentação Reconhecimento de Fala 3.6.1

# Verificar instalação[¶](#verificar-instalacao "Link permanente para este título")

Utilize o comando `cpqdasr-info` para verificar as informações de instalação
do servidor ASR. Siga as instruções a seguir.

**1) Abra um console na máquina onde foi instalado o servidor de ASR**

**2) Execute o comando cpqdasr-info**

> Execute o comando `cpqdasr-info`. Este comando seguinte exibe algumas
> informações relativas à instalação do ASR.
>
> No exemplo seguinte, o ASR foi instalado juntamente com o modelo acústico
> e modelo para fala livre (SLM) para o Português do Brasil, com áudio de 8kHz:
>
> ```
> $ cpqdasr-info
>
> === CPqD ASR information ===
>
> Created: 2024-07-10T11:09:00-03:00
>
> --- Machine information ---
>
> Linux: "Ubuntu 22.04.4 LTS"
> Hostname: DELL5177V04
> MemTotal: 31773,1 MB
> MemAvailable: 5428,34 MB
> CPU(s): 12
> Disk space [/opt/cpqd/asr]: 129G
> Disk space [/var/log/cpqd/asr]: 129G
> Java installed: OpenJDK Runtime Environment (build 17.0.11+9-Ubuntu-122.04.1)
>
> --- ASR packages installed ---
>
> am-ptbr-8k-general-v8.2
> cpqd-asr-engine-RHEL78-3.9.3
> cpqd-asr-server
> grammar-ptbr-builtin-1.2.1
> slm-ptbr-general-v4.0-am-ptbr-8k-general-v8
>
> --- ASR configuration ---
>
> Language package: ptbr-8k-general-v8
> Language: ptbr
> Audio sampling rate (Hz): 8k
> SLM: builtin:slm/general
> SLM installed: true
> License type: server
> License ID: N*ASR-68157526-SLAUY-RRQDR*ORMX-94AB
> Channels: 10000
> ```

**3) Verifique o retorno do comando**

> > Entenda as informações retornadas pelo comando cpqdasr-info:
>
> **3.1) Seção “Machine information”**
>
> Apresenta informações sobre a máquina e alguns recursos disponíveis para
> execução do ASR (memória, espaço em disco, CPU, versão do Java). Verifique os
> requisitos indicados na seção [requisitos de instalação](requirements.html#install-reqs).
>
> ```
> --- Machine information ---
>
> Linux: "Ubuntu 22.04.4 LTS"
> Hostname: DELL5177V04
> MemTotal: 31773,1 MB
> MemAvailable: 5428,34 MB
> CPU(s): 12
> Disk space [/opt/cpqd/asr]: 129G
> Disk space [/var/log/cpqd/asr]: 129G
> Java installed: OpenJDK Runtime Environment (build 17.0.11+9-Ubuntu-122.04.1)
> ```
>
> **3.2) Seção “ASR packages installed”**
>
> Apresenta a lista de pacotes do ASR instalados (motor, servidor, modelo
> acústico e modelo de fala livre).
>
> ```
> --- ASR packages installed ---
>
> am-ptbr-8k-general-v8.2
> cpqd-asr-engine-RHEL78-3.9.3
> cpqd-asr-server
> grammar-ptbr-builtin-1.2.1
> slm-ptbr-general-v4.0-am-ptbr-8k-general-v8
> ```
>
> **3.3) Seção “ASR configuration”**
>
> Apresenta algumas configurações relevantes do ASR:
>
> * Pacote do idioma instalado (*Language package*)
> * Taxa de amostragem do áudio (*Audio sampling rate*)
> * Modelo para fala livre instalado (*SLM*)
> * ID da licença (*License ID*)
> * Canais disponíveis para uso (*Channels*)
>
> ```
> --- ASR configuration ---
>
> Language package: ptbr-8k-general-v8
> Language: ptbr
> Audio sampling rate (Hz): 8k
> SLM: builtin:slm/general
> SLM installed: true
> License type: server
> License ID: N*ASR-68157526-SLAUY-RRQDR*ORMX-94AB
> Channels: 10000
> ```

**4) Mensagens de alerta**

> O comando também pode apresentar mensagens de *alerta* (Seção *WARNING
> MESSAGES*) que devem ser verificadas pelo usuário para determinar se são um
> problema ou não. No exemplo, o modelo de fala livre está instalado mas não foi
> habilitado para pré-carregamento.
>
> ```
> ##### WARNING MESSAGES #####
>
> * Found an SLM package installed but it is not configured using '--lm.preloadModels' property in 'engine.conf' file
> ```
