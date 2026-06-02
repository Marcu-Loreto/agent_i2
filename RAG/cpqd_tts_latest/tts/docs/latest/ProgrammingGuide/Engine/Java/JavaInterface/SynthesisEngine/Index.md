---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/SynthesisEngine/Index.html"
title: "Classe SynthesisEngine — Documentação Texto Fala 26.5.0"
---

# Classe SynthesisEngine — Documentação Texto Fala 26.5.0

# Classe *SynthesisEngine*[¶](#classe-synthesisengine "Link permanente para este título")

* [SynthesisEngine](ctor.html)
* [createSession](createSession.html)
* [loadVoice](loadVoice.html)
* [unloadVoice](unloadVoice.html)
* [loadPlugin](loadPlugin.html)
* [unloadPlugin](unloadPlugin.html)
* [getEngineInfo](getEngineInfo.html)
* [enumerateVoices](enumerateVoices.html)
* [enumerateEncoders](enumerateEncoders.html)
* [loadTemplate](loadTemplate.html)
* [loadTemplateFromString](loadTemplateFromString.html)
* [unloadTemplate](unloadTemplate.html)
* [processMessage](processMessage.html)
* [registerInterpretation](registerInterpretation.html)
* [validateSSML](validateSSML.html)

A classe **SynthesisEngine** é responsável por carregar e inicializar o **Texto Fala**.

|  |  |
| --- | --- |
| **Método** | **Resumo** |
| [SynthesisEngine](ctor.html#java-synthesisengine-ctor) | Constrói um objeto **SynthesisEngine** inicializando o **Texto Fala**. |
| [createSession](createSession.html#java-synthesisengine-createsession) | Cria uma sessão de síntese. A sessão permite a conversão de texto em fala. |
| [loadVoice](loadVoice.html#java-synthesisengine-loadvoice) | Carrega uma voz a partir de um arquivo em disco. |
| [unloadVoice](unloadVoice.html#java-synthesisengine-unloadvoice) | Descarrega uma voz. |
| [loadPlugin](loadPlugin.html#java-synthesisengine-loadplugin) | Carrega um plugin. |
| [unloadPlugin](unloadPlugin.html#java-synthesisengine-unloadplugin) | Descarrega um plugin. |
| [getEngineInfo](getEngineInfo.html#java-synthesisengine-getengineinfo) | Retorna informações sobre o **Texto Fala**. |
| [enumerateVoices](enumerateVoices.html#java-synthesisengine-enumeratevoices) | Retorna a lista de vozes atualmente carregadas. |
| [enumerateEncoders](enumerateEncoders.html#java-synthesisengine-enumerateencoders) | Retorna a lista de codificações de áudio disponíveis. |
| [loadTemplate](loadTemplate.html#java-synthesisengine-loadtemplate) | Carrega um template a partir de um arquivo. |
| [loadTemplateFromString](loadTemplateFromString.html#java-synthesisengine-loadtemplatefromstring) | Carrega um template a partir de uma string. |
| [unloadTemplate](unloadTemplate.html#java-synthesisengine-unloadtemplate) | Descarrega um template. |
| [registerInterpretation](registerInterpretation.html#java-synthesisengine-registerinterpretation) | Registra uma callback do usuário. |
| [processMessage](processMessage.html#java-synthesisengine-processmessage) | Processa uma mensagem. |
| [validateSSML](validateSSML.html#java-synthesisengine-validatessml) | Verifica se um texto SSML é válido. |
