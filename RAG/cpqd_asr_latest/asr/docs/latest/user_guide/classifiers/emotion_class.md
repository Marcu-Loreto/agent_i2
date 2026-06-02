---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/user_guide/classifiers/emotion_class.html"
title: "EMOTION CLASS — Documentação Reconhecimento de Fala 3.6.1"
---

# EMOTION CLASS — Documentação Reconhecimento de Fala 3.6.1

# EMOTION CLASS[¶](#emotion-class "Link permanente para este título")

A evolução do resultado do reconhecimento de emoções a partir da fala considera as seguintes categorias:

> * Irritado, neutro, triste, feliz

O audio é submetido a uma avaliação de neutralidade e se houver sentimento na fala, este é submetido a um modelo que avalia as emoções.
Nesta evolução é retornada a categoria de emoção classificada pelo modelo como a mais provável, não havendo scores ou pontuações retornadas.

A estrutura possui os seguintes campos:

* **event** [string] - indica o tipo de objeto. Valores válidos:

  > + **EMOTION RESULT**: quando o objeto é o resultado do reconhecimento de emoções.
* **emotion** [string] - emoção com maior probabilidade.

Exemplo de retorno para o modo simples:

```
{
 "emotion_class": {
      "event": "EMOTION RESULT",
      "emotion": "Irritado"
    }
}	
```
