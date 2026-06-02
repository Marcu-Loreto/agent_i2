---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Rest/Methods/RestDownloadV1.html"
title: "Download — Documentação Texto Fala 26.5.0"
---

# Download — Documentação Texto Fala 26.5.0

# Download[¶](#download "Link permanente para este título")

Realiza o download do arquivo de áudio gerado pelo método “textToSpeech”.

**Requisição**

```
GET /tts/rest/v1/download/{id}
```

**HTTP Headers**

> |  |  |
> | --- | --- |
> | *Accept* | Indica o formato do áudio sintetizado. Formato válido:  * *application/octet-stream* – áudio puro sem cabeçalho |

**Parâmetros da requisição**

> |  |  |
> | --- | --- |
> | *id* | Identificação do áudio gerado pelo método “textToSpeech” |

**Resultado**
:   *Stream* de *bytes* de áudio.

**Exemplos**

Chamada REST:

```
curl -X GET \
 --header "Accept: application/octet-stream" \
 "http://<TTS_SERVER>:9090/tts/rest/v1/download/635f27630869c331132945f56ffe8dba2bdc04e07b01244c714cf464de1ce084"
```

Nota

* Para testar esse serviço no ambiente de demonstração do CPQD, utilize a URL <http://speech.cpqd.com.br/tts> seguido do método da API REST.
* O acesso ao ambiente de demonstração exige uso de uma credencial de acesso fornecida pelo CPQD. Utilize o parâmetro `--user username:passwd` no comando **curl** para enviar as credenciais na execução do método.
