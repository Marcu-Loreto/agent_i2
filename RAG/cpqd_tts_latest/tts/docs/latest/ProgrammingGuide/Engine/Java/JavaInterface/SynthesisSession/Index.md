---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisSession/Index.html"
title: "Classe SynthesisSession — Documentação Texto Fala 26.5.0"
---

# Classe SynthesisSession — Documentação Texto Fala 26.5.0

# Classe *SynthesisSession*[¶](#classe-synthesissession "Link permanente para este título")

* [setRate](setRate.html)
* [getRate](getRate.html)
* [setVolume](setVolume.html)
* [getVolume](getVolume.html)
* [setPitch](setPitch.html)
* [getPitch](getPitch.html)
* [setEnableSSML](setEnableSSML.html)
* [getEnableSSML](getEnableSSML.html)
* [setEncoderName](setEncoderName.html)
* [getEncoderName](getEncoderName.html)
* [setVoiceName](setVoiceName.html)
* [getVoiceName](getVoiceName.html)
* [setBeginSilence](setBeginSilence.html)
* [getBeginSilence](getBeginSilence.html)
* [setEndSilence](setEndSilence.html)
* [getEndSilence](getEndSilence.html)
* [textToSpeech](textToSpeech.html)
* [textToSpeechStream](textToSpeechStream.html)
* [getAudio](getAudio.html)
* [saveAudio](saveAudio.html)
* [getAudioInfo](getAudioInfo.html)
* [getSessionInfo](getSessionInfo.html)
* [release](release.html)

A classe **SynthesisSession** representa uma sessão do **Texto Fala**. Sessões definem um contexto *thread-safe* no qual pode-se parametrizar e efetuar uma ou mais sínteses de fala. A sessão também armazena a fala sintetizada após utilizar as funções de síntese.

|  |  |
| --- | --- |
| **Método** | **Resumo** |
| [setRate](setRate.html#java-synthesissession-setrate) | Define o ritmo da fala. |
| [getRate](getRate.html#java-synthesissession-getrate) | Retorna a configuração de ritmo. |
| [setVolume](setVolume.html#java-synthesissession-setvolume) | Define o volume. |
| [getVolume](getVolume.html#java-synthesissession-getvolume) | Retorna a configuração de volume. |
| [setPitch](setPitch.html#java-synthesissession-setpitch) | Define o *pitch* da voz, deixando-a grave ou aguda. |
| [getPitch](getPitch.html#java-synthesissession-getpitch) | Retorna a configuração de *pitch*. |
| [setEnableSSML](setEnableSSML.html#java-synthesissession-setenablessml) | Habilita ou desabilita o interpretador SSML. |
| [getEnableSSML](getEnableSSML.html#java-synthesissession-getenablessml) | Indica se o interpretador SSML está habilitado. |
| [setEncoderName](setEncoderName.html#java-synthesissession-setencodername) | Define o nome do codificador de áudio. |
| [getEncoderName](getEncoderName.html#java-synthesissession-getencodername) | Retorna o nome do codificador de áudio em uso. |
| [setVoiceName](setVoiceName.html#java-synthesissession-setvoicename) | Define o nome da voz padrão. |
| [getVoiceName](getVoiceName.html#java-synthesissession-getvoicename) | Retorna o nome da voz padrão. |
| [setBeginSilence](setBeginSilence.html#java-synthesissession-setbeginsilence) | Define a duração do silêncio inicial. |
| [getBeginSilence](getBeginSilence.html#java-synthesissession-getbeginsilence) | Retorna a duração do silêncio inicial. |
| [setEndSilence](setEndSilence.html#java-synthesissession-setendsilence) | Define a duração do silêncio final. |
| [getEndSilence](getEndSilence.html#java-synthesissession-getendsilence) | Retorna a duração do silêncio final. |
| [textToSpeech](textToSpeech.html#java-synthesissession-texttospeech) | Efetua uma conversão de texto em fala de forma síncrona. |
| [textToSpeechStream](textToSpeechStream.html#java-synthesissession-texttospeechstream) | Efetua uma conversão de texto em fala via *streaming*. |
| [getAudio](getAudio.html#java-synthesissession-getaudio) | Retorna o áudio contido na sessão. |
| [saveAudio](saveAudio.html#java-synthesissession-saveaudio) | Salva o áudio contido na sessão em um arquivo em disco. |
| [getAudioInfo](getAudioInfo.html#java-synthesissession-getaudioinfo) | Retorna detalhes sobre o áudio resultante da conversão de texto em fala. |
| [getSessionInfo](getSessionInfo.html#java-synthesissession-getsessioninfo) | Retorna informações sobre uma sessão de síntese. |
| [release](release.html#java-synthesissession-release) | Libera a sessão. |
