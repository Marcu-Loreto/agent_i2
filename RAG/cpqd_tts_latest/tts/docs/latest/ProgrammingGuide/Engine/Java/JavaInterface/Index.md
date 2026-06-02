---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/Index.html"
title: "Interface de Programação — Documentação Texto Fala 26.5.0"
---

# Interface de Programação — Documentação Texto Fala 26.5.0

# Interface de Programação[¶](#interface-de-programacao "Link permanente para este título")

* [Classe *SynthesisEngine*](SynthesisEngine/Index.html)
  + [SynthesisEngine](SynthesisEngine/ctor.html)
  + [createSession](SynthesisEngine/createSession.html)
  + [loadVoice](SynthesisEngine/loadVoice.html)
  + [unloadVoice](SynthesisEngine/unloadVoice.html)
  + [loadPlugin](SynthesisEngine/loadPlugin.html)
  + [unloadPlugin](SynthesisEngine/unloadPlugin.html)
  + [getEngineInfo](SynthesisEngine/getEngineInfo.html)
  + [enumerateVoices](SynthesisEngine/enumerateVoices.html)
  + [enumerateEncoders](SynthesisEngine/enumerateEncoders.html)
  + [loadTemplate](SynthesisEngine/loadTemplate.html)
  + [loadTemplateFromString](SynthesisEngine/loadTemplateFromString.html)
  + [unloadTemplate](SynthesisEngine/unloadTemplate.html)
  + [processMessage](SynthesisEngine/processMessage.html)
  + [registerInterpretation](SynthesisEngine/registerInterpretation.html)
  + [validateSSML](SynthesisEngine/validateSSML.html)
* [Classe *SynthesisSession*](SynthesisSession/Index.html)
  + [setRate](SynthesisSession/setRate.html)
  + [getRate](SynthesisSession/getRate.html)
  + [setVolume](SynthesisSession/setVolume.html)
  + [getVolume](SynthesisSession/getVolume.html)
  + [setPitch](SynthesisSession/setPitch.html)
  + [getPitch](SynthesisSession/getPitch.html)
  + [setEnableSSML](SynthesisSession/setEnableSSML.html)
  + [getEnableSSML](SynthesisSession/getEnableSSML.html)
  + [setEncoderName](SynthesisSession/setEncoderName.html)
  + [getEncoderName](SynthesisSession/getEncoderName.html)
  + [setVoiceName](SynthesisSession/setVoiceName.html)
  + [getVoiceName](SynthesisSession/getVoiceName.html)
  + [setBeginSilence](SynthesisSession/setBeginSilence.html)
  + [getBeginSilence](SynthesisSession/getBeginSilence.html)
  + [setEndSilence](SynthesisSession/setEndSilence.html)
  + [getEndSilence](SynthesisSession/getEndSilence.html)
  + [textToSpeech](SynthesisSession/textToSpeech.html)
  + [textToSpeechStream](SynthesisSession/textToSpeechStream.html)
  + [getAudio](SynthesisSession/getAudio.html)
  + [saveAudio](SynthesisSession/saveAudio.html)
  + [getAudioInfo](SynthesisSession/getAudioInfo.html)
  + [getSessionInfo](SynthesisSession/getSessionInfo.html)
  + [release](SynthesisSession/release.html)
* [Classe *SynthesisException*](SynthesisException/Index.html)
  + [getMessage](SynthesisException/getMessage.html)
  + [getCode](SynthesisException/getCode.html)
  + [getSubCode](SynthesisException/getSubCode.html)
* [Classe *SynthesisListener*](SynthesisListener/Index.html)
  + [receivedAudio](SynthesisListener/receivedAudio.html)
* [Classe *VoiceInfo*](VoiceInfo/Index.html)
  + [getName](VoiceInfo/getName.html)
  + [getFileName](VoiceInfo/getFileName.html)
  + [getMemorySize](VoiceInfo/getMemorySize.html)
  + [getFileSize](VoiceInfo/getFileSize.html)
  + [getAge](VoiceInfo/getAge.html)
  + [getGender](VoiceInfo/getGender.html)
  + [getLanguage](VoiceInfo/getLanguage.html)
* [Classe *SessionInfo*](SessionInfo/Index.html)
  + [getVoiceName](SessionInfo/getVoiceName.html)
  + [getSynthesisCount](SessionInfo/getSynthesisCount.html)
  + [getSynthesisTime](SessionInfo/getSynthesisTime.html)
* [Classe *EngineInfo*](EngineInfo/Index.html)
  + [getVersion](EngineInfo/getVersion.html)
  + [getMaxSessions](EngineInfo/getMaxSessions.html)
  + [getCustomerName](EngineInfo/getCustomerName.html)
  + [getCurrentSessions](EngineInfo/getCurrentSessions.html)
  + [getOperationState](EngineInfo/getOperationState.html)
  + [getRemainingTime](EngineInfo/getRemainingTime.html)
  + [getCommunicationErrors](EngineInfo/getCommunicationErrors.html)
  + [getSynthesisCount](EngineInfo/getSynthesisCount.html)
  + [getSynthesisTime](EngineInfo/getSynthesisTime.html)
  + [getLicenseServerURI](EngineInfo/getLicenseServerURI.html)
* [Classe *AudioInfo*](AudioInfo/Index.html)
  + [getDuration](AudioInfo/getDuration.html)
  + [getLength](AudioInfo/getLength.html)
  + [getBitsPerSample](AudioInfo/getBitsPerSample.html)
  + [getChannels](AudioInfo/getChannels.html)
  + [getSampleRate](AudioInfo/getSampleRate.html)
* [Classe *EncoderInfo*](EncoderInfo/Index.html)
  + [getName](EncoderInfo/getName.html)
  + [getDescription](EncoderInfo/getDescription.html)
  + [getCodec](EncoderInfo/getCodec.html)
  + [getSampleRate](EncoderInfo/getSampleRate.html)
  + [getBitsPerSample](EncoderInfo/getBitsPerSample.html)
  + [getChannels](EncoderInfo/getChannels.html)
  + [getFlags](EncoderInfo/getFlags.html)
* [Classe *InterpretedListener*](InterpretedListener/Index.html)
  + [callback](InterpretedListener/callback.html)
  + [InterpretedListener](InterpretedListener/ctor.html)

A interface de programação Java do **Texto Fala** é composta por um conjunto de classes que permitem o acesso às funcionalidades do produto utilizando biblioteca dinâmica (`libcpqdtts.dll` em Windows e `libcpqdtts.so` em GNU/Linux).

O código fonte da interface de programação Java está disponível publicamente no GitHub: <https://github.com/CPqD/tts-sdk-java>.

|  |  |
| --- | --- |
| **Classe** | **Resumo** |
| [SynthesisEngine](SynthesisEngine/Index.html#java-synthesisengine) | Classe utilizada para acessar as funcionalidades do **Texto Fala**. |
| [SynthesisSession](SynthesisSession/Index.html#java-synthesissession) | Representa uma sessão de síntese de fala. |
| [SynthesisException](SynthesisException/Index.html#java-synthesisexception) | Tipo para exceções lançadas pelo **Texto Fala**. |
| [SynthesisListener](SynthesisListener/Index.html#java-synthesislistener) | Interface para *listeners* que recebem o áudio na síntese via *streaming*. |
| [VoiceInfo](VoiceInfo/Index.html#java-voiceinfo) | Armazena informações relativas à uma voz. |
| [SessionInfo](SessionInfo/Index.html#java-sessioninfo) | Armazena informações relativas à uma sessão. |
| [EngineInfo](EngineInfo/Index.html#java-engineinfo) | Armazena informações relativas ao **Texto Fala**. |
| [AudioInfo](AudioInfo/Index.html#java-audioinfo) | Armazena informações relativas ao áudio sintetizado. |
| [EncoderInfo](EncoderInfo/Index.html#java-encoderinfo) | Armazena informações relativas à uma voz. |
| [InterpretedListener](InterpretedListener/Index.html#java-interpretedlistener) | Define os métodos a serem implementados pelos listeners. |
