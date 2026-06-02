---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/GRPC/messages.html"
title: "Mensagens — Documentação Texto Fala 26.5.0"
---

# Mensagens — Documentação Texto Fala 26.5.0

# Mensagens[¶](#mensagens "Link permanente para este título")

## EncoderInfo[¶](#encoderinfo "Link permanente para este título")

Objeto contendo informações sobre um *encoder*.

name
:   **string** Nome do *encoder*.

codec
:   **string** Nome do codec de áudio utilizado.

sample\_rate
:   **string** Taxa de amostragem.

bits\_per\_sample
:   **int32** Número de bits por amostra.

channels
:   **int32** Número de canais.

description
:   **string** Descrição do *encoder*.

## VoiceInfo[¶](#voiceinfo "Link permanente para este título")

Objeto contendo informações sobre uma voz.

name
:   **string** Nome da voz.

language
:   **string** Idioma da voz. Os valores válidos são: `pt-br` (Português do Brasil), `es` (Espanhol Latino-Americano) e `en` (Inglês Americano).

file\_name
:   **string** Caminho do arquivo de voz.

file\_size
:   **int32** Tamanho do arquivo de voz, em *bytes*.

memory\_size
:   **int32** Quantidade aproximada de memória utilizada pela voz, em *bytes*.

age
:   **string** Indicador de idade. Os valores válidos são: `CHILD`, `TEENAGER`, `YOUNG_ADULT`, `MIDDLE_ADULT`, `OLDER_ADULT` e `NEUTRAL`.

gender
:   **string** Indicador de gênero. Os valores válidos são: `FEMALE`, `MALE` e `NEUTRAL`.
