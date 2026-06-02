---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/loadVoice.html"
title: "loadVoice — Documentação Texto Fala 26.5.0"
---

# loadVoice — Documentação Texto Fala 26.5.0

# loadVoice[¶](#loadvoice "Link permanente para este título")

Carrega um arquivo de voz para que possa ser utilizado pelo **Texto Fala**. A voz será carregada somente se os plugins de [módulo linguístico](../../../../../Overview/Architecture.html#section-languagemodule) e [módulo de síntese](../../../../../Overview/Architecture.html#section-synthesismodule) correspondentes já estiverem carregados.

A voz carregada será identificada pelo seu nome de arquivo. Assim, se um programa invocar a função indicando o caminho `/opt/cpqd/tts/engine/rosana-compact.voice`, a voz será identificada pela expressão `rosana-compact.voice`. Uma vez carregada, a voz estará disponível para uso por uma ou mais sessões de síntese, até que seja explicitamente descarregada através do método [unloadVoice](unloadVoice.html#java-synthesisengine-unloadvoice).

```
public void loadVoice( String fileName ) throws SynthesisException
```

fileName
:   Caminho do arquivo de voz a ser carregado. Caminhos relativos são considerados a partir do diretório de instalação do produto, conforme indicado no construtor [SynthesisEngine](ctor.html#java-synthesisengine-ctor).
