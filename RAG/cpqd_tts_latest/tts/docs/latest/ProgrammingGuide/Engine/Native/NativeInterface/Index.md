---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Native/NativeInterface/Index.html"
title: "Interface de Programação — Documentação Texto Fala 26.5.0"
---

# Interface de Programação — Documentação Texto Fala 26.5.0

# Interface de Programação[¶](#interface-de-programacao "Link permanente para este título")

* [TTS\_Initialize](TTS_Initialize.html)
* [TTS\_Terminate](TTS_Terminate.html)
* [TTS\_LoadPlugin](TTS_LoadPlugin.html)
* [TTS\_UnloadPlugin](TTS_UnloadPlugin.html)
* [TTS\_LoadVoice](TTS_LoadVoice.html)
* [TTS\_UnloadVoice](TTS_UnloadVoice.html)
* [TTS\_CreateSession](TTS_CreateSession.html)
* [TTS\_ReleaseSession](TTS_ReleaseSession.html)
* [TTS\_TextToSpeech](TTS_TextToSpeech.html)
* [TTS\_TextToSpeechStream](TTS_TextToSpeechStream.html)
* [TTS\_GetAudioLength](TTS_GetAudioLength.html)
* [TTS\_CopyAudio](TTS_CopyAudio.html)
* [TTS\_SaveAudio](TTS_SaveAudio.html)
* [TTS\_GetEngineInfo](TTS_GetEngineInfo.html)
* [TTS\_GetSessionInfo](TTS_GetSessionInfo.html)
* [TTS\_GetAudioInfo](TTS_GetAudioInfo.html)
* [TTS\_GetStringParameterLength](TTS_GetStringParameterLength.html)
* [TTS\_GetStringParameter](TTS_GetStringParameter.html)
* [TTS\_GetFloatParameter](TTS_GetFloatParameter.html)
* [TTS\_GetBooleanParameter](TTS_GetBooleanParameter.html)
* [TTS\_SetStringParameter](TTS_SetStringParameter.html)
* [TTS\_SetFloatParameter](TTS_SetFloatParameter.html)
* [TTS\_SetBooleanParameter](TTS_SetBooleanParameter.html)
* [TTS\_EnumerateEncoders](TTS_EnumerateEncoders.html)
* [TTS\_EnumerateVoices](TTS_EnumerateVoices.html)
* [TTS\_GetLastError](TTS_GetLastError.html)
* [TTS\_Free](TTS_Free.html)
* [TTS\_LoadTemplate](TTS_LoadTemplate.html)
* [TTS\_LoadTemplateFromString](TTS_LoadTemplateFromString.html)
* [TTS\_UnloadTemplate](TTS_UnloadTemplate.html)
* [TTS\_ProcessMessage](TTS_ProcessMessage.html)
* [TTS\_ValidateSSML](TTS_ValidateSSML.html)
* [TTS\_RegisterInterpretation](TTS_RegisterInterpretation.html)

O *framework* do **Texto Fala** é composto por uma biblioteca dinâmica (`libcpqdtts.dll` em Windows e `libcpqdtts.so` em GNU/Linux) que expõe as funções necessárias para inicializar, executar e finalizar o mecanismo de síntese de fala. A tabela abaixo apresenta as funções públicas da API, declaradas no arquivo `<cpqd-tts/tts.h>`.

|  |  |
| --- | --- |
| **Função** | **Resumo** |
| [TTS\_Initialize](TTS_Initialize.html#section-tts-initialize) | Inicializa a biblioteca **Texto Fala**. |
| [TTS\_Terminate](TTS_Terminate.html#section-tts-terminate) | Finaliza a biblioteca **Texto Fala** e libera os recursos alocados. |
| [TTS\_LoadPlugin](TTS_LoadPlugin.html#section-tts-loadplugin) | Carrega um plugin. |
| [TTS\_UnloadPlugin](TTS_UnloadPlugin.html#section-tts-unloadplugin) | Descarrega um plugin. |
| [TTS\_LoadVoice](TTS_LoadVoice.html#section-tts-loadvoice) | Carrega uma voz a partir de um arquivo em disco. |
| [TTS\_UnloadVoice](TTS_UnloadVoice.html#section-tts-unloadvoice) | Descarrega uma voz. |
| [TTS\_CreateSession](TTS_CreateSession.html#section-tts-createsession) | Cria uma sessão de síntese. A sessão permite a conversão de texto em fala. |
| [TTS\_ReleaseSession](TTS_ReleaseSession.html#section-tts-releasesession) | Libera uma sessão e seus os recursos associados. |
| [TTS\_TextToSpeech](TTS_TextToSpeech.html#section-tts-texttospeech) | Efetua uma conversão de texto em fala de forma síncrona. |
| [TTS\_TextToSpeechStream](TTS_TextToSpeechStream.html#section-tts-texttospeechstream) | Efetua uma conversão de texto em fala via *streaming*. |
| [TTS\_GetAudioLength](TTS_GetAudioLength.html#section-tts-getaudiolength) | Informa a quantidade de memória necessária para armazenar o áudio contido na sessão. |
| [TTS\_CopyAudio](TTS_CopyAudio.html#section-tts-copyaudio) | Copia o áudio contido na sessão para uma região de memória da aplicação. |
| [TTS\_SaveAudio](TTS_SaveAudio.html#section-tts-saveaudio) | Salva o áudio contido na sessão em um arquivo em disco. |
| [TTS\_GetEngineInfo](TTS_GetEngineInfo.html#section-tts-getengineinfo) | Retorna informações sobre o **Texto Fala**. |
| [TTS\_GetSessionInfo](TTS_GetSessionInfo.html#section-tts-getsessioninfo) | Retorna informações sobre uma sessão de síntese. |
| [TTS\_GetAudioInfo](TTS_GetAudioInfo.html#section-tts-getaudioinfo) | Retorna detalhes sobre o áudio resultante da conversão de texto em fala. |
| [TTS\_GetStringParameterLength](TTS_GetStringParameterLength.html#section-tts-getstringparameterlength) | Retorna o comprimento, em bytes, do valor de um parâmetro textual. |
| [TTS\_GetStringParameter](TTS_GetStringParameter.html#section-tts-getstringparameter) | Retorna o valor de um parâmetro textual. |
| [TTS\_GetFloatParameter](TTS_GetFloatParameter.html#section-tts-getfloatparameter) | Retorna o valor de um parâmetro numérico ponto-flutuante. |
| [TTS\_GetBooleanParameter](TTS_GetBooleanParameter.html#section-tts-getbooleanparameter) | Retorna o valor de um parâmetro binário. |
| [TTS\_SetStringParameter](TTS_SetStringParameter.html#section-tts-setstringparameter) | Define o valor de um parâmetro textual. |
| [TTS\_SetFloatParameter](TTS_SetFloatParameter.html#section-tts-setfloatparameter) | Define o valor de um parâmetro numérico ponto-flutuante. |
| [TTS\_SetBooleanParameter](TTS_SetBooleanParameter.html#section-tts-setbooleanparameter) | Define o valor de um parâmetro binário. |
| [TTS\_EnumerateEncoders](TTS_EnumerateEncoders.html#section-tts-enumerateencoders) | Retorna a lista de codificações de áudio disponíveis. |
| [TTS\_EnumerateVoices](TTS_EnumerateVoices.html#section-tts-enumeratevoices) | Retorna a lista de vozes atualmente carregadas. |
| [TTS\_GetLastError](TTS_GetLastError.html#section-tts-getlasterror) | Retorna detalhes sobre o erro ocorrido na última chamada da API. |
| [TTS\_Free](TTS_Free.html#section-tts-free) | Libera uma região memória alocada pelo **Texto Fala**. |
| [TTS\_LoadTemplate](TTS_LoadTemplate.html#section-tts-loadtemplate) | Carrega um template a partir de um arquivo. |
| [TTS\_LoadTemplateFromString](TTS_LoadTemplateFromString.html#section-tts-loadtemplatefromstring) | Carrega um template a partir de uma string. |
| [TTS\_ProcessMessage](TTS_ProcessMessage.html#section-tts-processmessage) | Processa uma mensagem. |
| [TTS\_ValidateSSML](TTS_ValidateSSML.html#section-tts-validatessml) | Verifica se um texto SSML é válido. |
| [TTS\_RegisterInterpretation](TTS_RegisterInterpretation.html#section-tts-registerinterpretation) | Registra uma callback do usuário. |
| [TTS\_UnloadTemplate](TTS_UnloadTemplate.html#section-tts-unloadtemplate) | Descarrega um template. |
