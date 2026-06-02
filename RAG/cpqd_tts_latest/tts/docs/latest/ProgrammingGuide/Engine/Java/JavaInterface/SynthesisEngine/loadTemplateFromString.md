---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/loadTemplateFromString.html"
title: "loadTemplateFromString — Documentação Texto Fala 26.5.0"
---

# loadTemplateFromString — Documentação Texto Fala 26.5.0

# loadTemplateFromString[¶](#loadtemplatefromstring "Link permanente para este título")

Carrega um template na biblioteca a partir de uma string. Após ser carregado, o template poderá ser utilizado no processamento das mensagens.

```
public void loadTemplateFromString( String name, String content ) throws SynthesisException
```

name
:   Nome do template a ser carregado. Esse nome será o mesmo utilizado na definição dos campos da mensagem.

content
:   Conteúdo do template.
