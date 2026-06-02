---
source_url: "https://speechweb.cpqd.com.br/bio/docs/latest/source/programming/rest/verify.html"
title: "POST rest/v3/verify — Documentação Biometria de Voz 4.1.0"
---

# POST rest/v3/verify — Documentação Biometria de Voz 4.1.0

# POST rest/v3/verify[¶](#post-rest-v3-verify "Link permanente para este título")

Efetua uma verificação biométrica com um ou mais áudios fornecidos.

A função permite efetuar a verificação com vários usuários, caso em que o áudio de entrada será comparado com o voiceprint de todos os usuários fornecidos, e resultados individuais serão retornados. Erros específicos dos usuários são reportados no resultado para o usuário correspondente e a função em si continua retornando sucesso. A função retornará erro apenas em caso de falhas gerais, como problemas com os áudios, parâmetros inválidos ou indisponibilidade do sistema.

## Requisição[¶](#requisicao "Link permanente para este título")

A requisição deve estar estruturada como multipart (Content-Type definido como `multipart/form-data`). O primeiro *boundary*, denominado `verify`, deve conter um objeto JSON (application/json) com os seguintes campos:

repository\_uri
:   **string** - URL do repositório biométrico. **Campo obrigatório**.

scenario
:   **string** - identificador único do cenário, incluindo o modelo. **Campo obrigatório**. Deve seguir os critérios definidos em [Cenário](../conceitos.html#section-conceitos).

user\_ids
:   **uint64** - Lista de identificadores de usuário que devem ser verificados com os áudios fornecidos pela aplicação. Devem ser informados como valores decimais positivos de até 63-bits. Podem ser indicados de `1` a `128` identificadores. Serão retornados resultados individuais para cada um destes usuários. **Campo obrigatório**.

media\_type
:   **string** - Formato do áudio fornecido. O valor padrão é `auto`. Saiba mais sobre os formatos aceitos em [Formatos de áudio](../conceitos.html#conc-formatosaudios)

verification\_threshold
:   **float** - Limiar de aceitação. Se o score da verificação for maior ou igual a este limiar, a decisão será `ACCEPTED`, caso contrário será `REJECTED`. Caso não seja informado, a decisão permanece `UNDECIDED`.

configuration
:   [BiometricConfig](messages.html#rest-biometricconfig) - Parâmetros de configuração da verificação.

Os demais *boundaries* devem conter, cada um deles, um áudio a ser utilizado na operação biométrica. São permitidos o envio de até 10 áudios, cada qual com tamanho de até 5MiB. O formato dos áudios depende do valor indicado em **media\_type**, no primeiro *boundary*. Não é permitido misturar áudios PCM Linear com áudios contendo cabeçalho.

Em caso de erro na validação dos argumentos de entrada ou na verificação biométrica, o endpoint deve retornar HTTP 400 com um objeto [ErrorInfo](messages.html#rest-errorinfo) descrevendo o problema.

## Resposta[¶](#resposta "Link permanente para este título")

A resposta é um objeto JSON contendo os seguintes campos:

transaction\_id
:   **uint64** - Identificador único da transação. Contém um valor decimal positivo de 63-bits.

results
:   [ResultInfo](messages.html#rest-resultinfo) - Lista de objetos contendo os resultados das verificações biométricas. Haverá uma entrada para cada usuário indicado na requisição.

utterances
:   [UtteranceInfo](messages.html#rest-utteranceinfo) - Lista de objetos contendo as informações sobre os enunciados nos áudios fornecidos. Este campo pode estar vazio ou ser omitido caso nenhum áudio tenha sido processado.

## Exemplo[¶](#exemplo "Link permanente para este título")

Chamada REST enviando o audio via multipart:

```
curl --request POST \
  --url http://10.245.15.2/bmt/rest/v3/verify \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: multipart/form-data' \
  --header 'User-Agent: insomnia/8.6.0' \
  --form 'verify={ "repository_uri": "http://service-repository-teste:9090",
  "scenario": "demo",
  "verification_threshold": 0.5,
  "user_ids": ["490499949419563008","490490457298569216"],
  "configuration":
                {
                        "logging_tag": "TESTES_LOG_TAG",
                        "max_constraint_behavior": "TRIM",
                        "min_speech": 1000,
                        "max_speech": 120000,
                        "end_silence": 500,
                        "min_utterances": 1,
                        "max_utterances": 20,
                        "end_silence": 1000
                }

        }' \

--form audio=@<path-to-file>/claudia_enroll.wav
```

Resultado JSON:

```
{
    "transaction_id": "537601147251195904",
    "results": [
        {
            "user_id": "537344520837138432",
            "score": 0.69527274,
            "decision": "REJECTED",
            "detail": {
                "biometric_decision": "ACCEPTED",
                "antispoofing_decision": "REJECTED",
                "antispoofing_reason": {
                    "synthetic_rejection": false,
                    "history_rejection": true
                }
            }
        }
    ],
    "utterances": [
        {
            "audio_counter": 0,
            "utterance_counter": 0,
            "utterance_duration": 4600,
            "ignored": false,
            "start_time": 1160,
            "end_time": 6560
        },
        {
            "audio_counter": 0,
            "utterance_counter": 1,
            "utterance_duration": 4070,
            "ignored": true,
            "ignored_cause": "Total utterances cannot be greater than max_utterances.",
            "start_time": 6940,
            "end_time": 11500
        }
    ]
}
```
