---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/install_procedure/engine.html"
title: "Instalação do motor de reconhecimento — Documentação Reconhecimento de Fala 3.6.1"
---

# Instalação do motor de reconhecimento — Documentação Reconhecimento de Fala 3.6.1

# Instalação do motor de reconhecimento[¶](#instalacao-do-motor-de-reconhecimento "Link permanente para este título")

**Na primeira instalação do ASR na máquina**, é necessário executar o
instalador `cpqd-asr-engine-VERSION.run`, informando o ID da licença
fornecida pelo CPQD e a quantidade de canais que deseja usar na máquina.

Aviso

A validação da licença usando o servidor de licenças NÃO funciona através de
proxy. O acesso deve ser liberado no FIREWALL de sua rede. Veja a seção
[Conexão com servidor de licença](../asr_license.html#license-connection).

No exemplo seguinte, adotamos um ID de licença ABABABA e 10 canais. Substitua
pelos valores corretos da sua instalação.

```
$ sudo ./cpqd-asr-engine-ubuntu-22.04.run  -- --license ABABABA --channels 10

Verifying archive integrity...  100%   All good.
Uncompressing cpqd-asr-engine  100%

Installing ASR Engine at [/opt/cpqd/asr]
Setting license channels to 10
Setting license ID to ABABABA
Success!
```

A opção de quantidade de canais permite distribuir o total de canais licenciado
em várias instalações diferentes. Se quiser usar todos os canais em uma só
instalação, informe o total de canais contratado. Caso queira distribuir a
quantidade de canais licenciada entre várias instalações, informe o valor
desejado, desde que a soma dos canais distribuídos em todas as instalações seja
igual ao valor contratado.
