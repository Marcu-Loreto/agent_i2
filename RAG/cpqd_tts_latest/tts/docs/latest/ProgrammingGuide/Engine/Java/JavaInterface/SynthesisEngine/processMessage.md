---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/processMessage.html"
title: "processMessage — Documentação Texto Fala 26.5.0"
---

# processMessage — Documentação Texto Fala 26.5.0

# processMessage[¶](#processmessage "Link permanente para este título")

Processa uma mensagem contendo um ou mais templates previamente carregados, gerando um **SSML** resultante.

```
public String processMessage( String message, int flags ) throws SynthesisException
```

message
:   Conteúdo da mensagem no formato [JSON](../../../Template/Index.html#template-exemplo-json).

flags
:   Esse campo pode conter os seguintes valores:

    > * TEMPLATE\_MESSAGE\_CHECK\_ALL (0x01): todo template definido da mensagem será verificado. Caso algum template seja definido na mensagem e não tenha sido carregado, uma exceção será lançada;
    > * TEMPLATE\_MESSAGE\_DONT\_CHECK (0x02): não será feita a checagem dos templates definidos na mensagem. Caso não haja templates carregados, o processamento da mensagem retornará uma string vazia;
    > * TEMPLATE\_MESSAGE\_FOUND\_ONE (0x03): haverá uma checagem dos templates definidos na mensagem. Para que não acha exceção, ao menos um template precisa ser encontrado.
    >
    > O valor default em caso de flag zerada é TEMPLATE\_MESSAGE\_CHECK\_ALL.

Retorna um valor `String` com o **SSML** resultante.
