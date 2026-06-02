---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Rest/Methods/RestVoices.html"
title: "Voices — Documentação Texto Fala 26.5.0"
---

# Voices — Documentação Texto Fala 26.5.0

# Voices[¶](#voices "Link permanente para este título")

Obtém a relação das vozes disponíveis.

**Requisição**

```
GET /tts/rest/v2/voices
```

**HTTP Headers**
:   *Nenhum.*

**Parâmetros da requisição**
:   *Nenhum.*

**Resultado**

> O resultado é um objeto que possui a seguinte estrutura:
>
> * **name**: nome da voz
> * **language**: idioma da voz

**Exemplos**

Chamada REST:

```
curl -X GET \
 --header "Accept: application/json" \
 "http://<TTS_SERVER>:9090/tts/rest/v2/voices"
```

Resultado JSON:

```
[
  {
    "name": "rosana-highquality.voice",
    "language": "pt-br"
  }
]
```

Resultado XML:

```
<VoiceInfos>
  <item>
    <name>rosana-highquality.voice</name>
    <language>pt-br</language>
  </item>
</VoiceInfos>
```

Nota

* Para testar esse serviço no ambiente de demonstração do CPQD, utilize a URL <http://speech.cpqd.com.br/tts> seguido do método da API REST.
* O acesso ao ambiente de demonstração exige uso de uma credencial de acesso fornecida pelo CPQD. Utilize o parâmetro `--user username:passwd` no comando **curl** para enviar as credenciais na execução do método.
