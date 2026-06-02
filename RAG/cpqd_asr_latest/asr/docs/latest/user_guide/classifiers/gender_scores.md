---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/user_guide/classifiers/gender_scores.html"
title: "GENDER SCORES — Documentação Reconhecimento de Fala 3.6.1"
---

# GENDER SCORES — Documentação Reconhecimento de Fala 3.6.1

# GENDER SCORES[¶](#gender-scores "Link permanente para este título")

Resultado do reconhecimento de gênero é uma classificação binária entre **masculino** e **feminino** a partir da fala.

A estrutura possui os seguintes campos:

* **event** [string] - indica o tipo de objeto. Valores válidos:

  > + **GENDER RESULT**: quando o objeto é o resultado do reconhecimento de gênero.
* **gender** [string] - gênero identificado a partir da fala. Valores: **M** e **F**.
* **p** [array] - probabilidades de cada gênero.

Exemplo:

```
{
"gender_scores": {
            "event": "GENDER RESULT",
            "gender": "F",
            "p": [
                0.1069468419244195,
                0.8930531580755805
            ]
        }
}		
```
