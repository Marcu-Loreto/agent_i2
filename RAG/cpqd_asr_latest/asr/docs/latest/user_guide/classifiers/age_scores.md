---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/user_guide/classifiers/age_scores.html"
title: "AGE SCORES — Documentação Reconhecimento de Fala 3.6.1"
---

# AGE SCORES — Documentação Reconhecimento de Fala 3.6.1

# AGE SCORES[¶](#age-scores "Link permanente para este título")

Resultado do reconhecimento de idade a partir da fala, que utiliza dois modelos simultâneos para gerar a estimativa. Um deles, calcula a probabilidade de cada idade entre 0 e 100 anos, e o outro considera a classificação por faixas etárias de 10 anos.

A versão 1 (v1) da estrutura possui os seguintes campos:

* **event** [string] - indica o tipo de objeto. Valores válidos:

  > + **AGE RESULT**: quando o objeto é o resultado do reconhecimento de idade.
* **age** [integer] - idade aproximada com maior probabilidade.
* **p** [array] - probabilidades de cada faixa etária entre 0 e 100.
* **confidence** [string] - índice de confiança do resultado, comparando as probabilidades das faixas com a idade estimada. Valores: **high, mid, low**.

Exemplo retorno v1:

```
{
"age_scores": {
            "event": "AGE RESULT",
            "age": "18",
            "confidence": "mid",
            "p": {
                "0-10": 0.2541536951483177,
                "10-20": 0.4479458491795138,
                "20-30": 0.11923719236185165,
                "30-40": 0.09528975158874317,
                "40-50": 0.03229153970721876,
                "50-60": 0.051064677714832724,
                "60-70": 1.72942946006081E-5,
                "70-80": 4.587343358461396E-19,
                "80-90": 1.4922880343415112E-12,
                "90-100": 3.42936259791791E-12
            }
   }	
}
```

A versão 2 (v2) da estrutura possui os seguintes campos:

* **event** [string] - indica o tipo de objeto. Valores válidos:
  :   + **AGE RESULT**: quando o objeto é o resultado do reconhecimento de idade.
* **age** [integer] - idade aproximada com maior probabilidade.
* **group** [string] - indica o grupo etário da idade classificada.
* **stage** [string] - classificação descritiva do grupo etário classificado. Valores válidos: menor, adulto ou idoso.

Exemplo retorno v2 (Rest/Websocket):

```
{
"age_scores": {
      "event": "AGE RESULT",
      "version": 2,
      "age": "37",
      "group": "[30-39]",
      "stage": "Adulto"
    }
}
```
