---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/loadTemplate.html"
title: "loadTemplate — Documentação Texto Fala 26.5.0"
---

# loadTemplate — Documentação Texto Fala 26.5.0

# loadTemplate[¶](#loadtemplate "Link permanente para este título")

Carrega um template na biblioteca a partir de um arquivo. O nome do template é extraído do caminho do arquivo. Após ser carregado, o template poderá ser utilizado no processamento das mensagens.

```
public void loadTemplate( String fileName ) throws SynthesisException
```

fileName
:   Caminho do arquivo de template a ser carregado.

    Nota

    O arquivo deve ter extensão .txt.
