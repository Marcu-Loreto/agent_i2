---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/EngineInfo/getOperationState.html"
title: "getOperationState — Documentação Texto Fala 26.5.0"
---

# getOperationState — Documentação Texto Fala 26.5.0

# getOperationState[¶](#getoperationstate "Link permanente para este título")

Retorna o estado de operação do produto, caso esteja utilizando o [Mecanismo de Proteção](../../../../../InstallationGuide/Installation/Protection.html#section-licenseserver).

```
public OperationState getOperationState()
```

Retorna um valor da enumeração `OperationState` indicando o estado de operação do produto. Os valores possíveis são:

ONLINE
:   O produto possui conectividade com o servidor de licenças e está operando normalmente.

OFFLINE
:   O produto *não* possui conectividade com o servidor de licenças, porém ainda está operando normalmente. Quando em modo *offline*, o produto funcionará por um intervalo de tempo determinado (consulte o método [getRemainingTime](getRemainingTime.html#java-engineinfo-getremainingtime)). Se a comunicação com o servidor de licenças for restabelecida antes do tempo expirar, o estado volta para **ONLINE**. Caso contrário, o estado muda para **BLOCKED** e o produto deixará de funcionar até que a comunicação seja restabelecida.

BLOCKED
:   O produto *não* possui conectividade com o servidor de licenças e está bloqueado.

UNKNOWN
:   A instalação do produto não utiliza o servidor de licenças.
