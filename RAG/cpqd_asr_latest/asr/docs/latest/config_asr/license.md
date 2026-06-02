---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/config_asr/license.html"
title: "Licença — Documentação Reconhecimento de Fala 3.6.1"
---

# Licença — Documentação Reconhecimento de Fala 3.6.1

# Licença[¶](#licenca "Link permanente para este título")

Parâmetros para configurar a licença de uso. Mais informações na seção
[Licença do ASR](../install_guide/asr_license.html#asr-license).

## licenseManager.host[¶](#licensemanager-host "Link permanente para este título")

> **Descrição**: Endereço IP do servidor de licenças.
>
> **Valores**: Valor textual. Valor default: “license38.cpqd.com.br”.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --licenseManager.host=license38.cpqd.com.br
> ```

## licenseManager.licenseId[¶](#licensemanager-licenseid "Link permanente para este título")

> **Descrição**: ID da licença para utilização do Reconhecimento de Fala. Pode ser usado por
> uma ou mais máquinas, desde que o número total de canais alocados seja menor
> ou igual ao máximo definido na licença.
>
> **Valores**: Valor textual. Valor deve ser fornecido pelo CPQD.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --licenseManager.licenseId=acbde000acbde000
> ```

## licenseManager.channels[¶](#licensemanager-channels "Link permanente para este título")

> **Descrição**: Número de canais alocados para essa instância do ASR.
>
> **Valores**: Valor informado pelo CPQD. Valor inteiro maior que zero.
>
> **Local**: `/opt/cpqd/asr/config/engine/engine.conf`
>
> **Exemplo**:
>
> ```
> --licenseManager.channels=1
> ```
