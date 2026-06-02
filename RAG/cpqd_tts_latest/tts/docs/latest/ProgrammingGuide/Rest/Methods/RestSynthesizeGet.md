---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Rest/Methods/RestSynthesizeGet.html"
title: "Synthesize (GET) — Documentação Texto Fala 26.5.0"
---

# Synthesize (GET) — Documentação Texto Fala 26.5.0

# Synthesize (GET)[¶](#synthesize-get "Link permanente para este título")

Converte texto em fala.

**Requisição**

```
GET /tts/rest/v2/synthesize
```

**HTTP Headers**

|  |  |
| --- | --- |
| *X-Account-Tag* | **(opcional)** Indica o utilizador. Esse campo pode ser utilizado para discriminar o consumo de uma equipe, cenário de uso ou subcliente. |

**Parâmetros da requisição**

> |  |  |
> | --- | --- |
> | *text* | O texto a ser convertido em áudio, codificado como URL |
> | *voice* | **(opcional)** o nome da voz. Veja valores válidos em “/rest/v2/voices” |
> | *encoder* | **(opcional)** O nome do *encoder* de áudio. Veja valores válidos em “/rest/v2/encoders” |
> | *volume* | **(opcional)** define o volume padrão. Valores aceitos: 0.0 (mudo) a 2.0 (alto). O valor padrão é 1.0. |
> | *rate* | **(opcional)** define o ritmo padrão. Valores aceitos: 0.3 (lento) a 3.0 (rápido). O valor padrão é 1.0. |
> | *filename* | **(opcional)** O nome do arquivo de áudio no download |
> | *cache* | **(opcional)** Indica se o áudio pode ser recuperado de memória *cache* ou se a síntese deve ser realizada (*boolean*) |

**Erros**
:   Os seguintes erros podem ser retornados.

    |  |  |
    | --- | --- |
    | *400* | o *volume* ou *rate* fora da faixa válida |
    | *404* | o *encoder* ou *voice* utilizado não é válido ou não está disponível |
    | *500* | erro interno no servidor que impediu o processamento da requisição |

**Resultado**
:   *Stream* de *bytes* de áudio.

**Exemplos**

Chamada REST:

```
curl -X GET \
 "http://<TTS_SERVER>:9090/tts/rest/v2/synthesize?text=Al%C3%B4%20Mundo!" \
 > audio.wav
```

Nota

* Para testar esse serviço no ambiente de demonstração do CPQD, utilize a URL <http://speech.cpqd.com.br/tts> seguido do método da API REST.
* O acesso ao ambiente de demonstração exige uso de uma credencial de acesso fornecida pelo CPQD. Utilize o parâmetro `--user username:passwd` no comando **curl** para enviar as credenciais na execução do método.
