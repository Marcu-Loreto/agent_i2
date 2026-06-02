---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/install_procedure/builtin_grammar.html"
title: "Instalação das gramáticas builtin — Documentação Reconhecimento de Fala 3.6.1"
---

# Instalação das gramáticas builtin — Documentação Reconhecimento de Fala 3.6.1

# Instalação das gramáticas builtin[¶](#instalacao-das-gramaticas-builtin "Link permanente para este título")

Se a aplicação usará reconhecimento com [gramáticas builtin](https://www.w3.org/TR/voicexml20/#dmlABuiltins), você deve instalar o pacote
de gramáticas builtin. Antes, você deve instalar o [motor de reconhecimento](engine.html#install-engine) e o [modelo acústico](acoustic_model.html#install-am). Depois, execute o
instalador `grammar-ptbr-builtin-VERSION.run`. Veja o exemplo seguinte:

```
$ sudo ./grammar-ptbr-builtin-1.0.0-rc.run

Verifying archive integrity...  100%   All good.
Uncompressing grammar-ptbr-builtin-1.0.0-rc  100%

Installing grammars at [/opt/cpqd/asr/lang/ptbr-8k-1.0.6/grammar]
* boolean.gram
* cnpj.gram
* code.gram
* cpf.gram
* currency.gram
* date.gram
* digits.gram
* integer.gram
* number.gram
* phone.gram
* time.gram

Success!
```
