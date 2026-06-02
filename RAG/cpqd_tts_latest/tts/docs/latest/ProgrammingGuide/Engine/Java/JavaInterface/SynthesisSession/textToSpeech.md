---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisSession/textToSpeech.html"
title: "textToSpeech — Documentação Texto Fala 26.5.0"
---

# textToSpeech — Documentação Texto Fala 26.5.0

# textToSpeech[¶](#texttospeech "Link permanente para este título")

Efetua uma conversão de texto em fala de forma síncrona. Nesse modo de operação o **Texto Fala** efetuará a síntese da fala relativa ao texto indicado e retornará apenas ao final do processo.

Após a execução dessa função, o áudio resultante estará armazenado na sessão e poderá se recuperado pelos métodos [getAudio](getAudio.html#java-synthesissession-getaudio) ou [getAudio](saveAudio.html#java-synthesissession-saveaudio). Caso a aplicação solicite outra síntese de fala na mesma sessão, o *buffer* de áudio da sessão será sobrescrito e passará a conter o áudio relativo do último pedido de síntese.

```
public void textToSpeech( String text ) throws SynthesisException
```

text
:   Texto de entrada a ser sintetizado. O texto deve estar codificado em UTF-8.
