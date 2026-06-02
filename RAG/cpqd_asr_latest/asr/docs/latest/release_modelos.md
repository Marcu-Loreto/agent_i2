---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/release_modelos.html"
title: "Release de Modelos — Documentação Reconhecimento de Fala 3.6.1"
---

# Release de Modelos — Documentação Reconhecimento de Fala 3.6.1

# Release de Modelos[¶](#release-de-modelos "Link permanente para este título")

## Português Brasileiro[¶](#portugues-brasileiro "Link permanente para este título")

### Gramática builtin[¶](#gramatica-builtin "Link permanente para este título")

* [KASR-2381] Configuração de CNPJ alfanumérico

  + [Abr/2026] Gramática genérica: `grammar-ptbr-builtin-1.3.1.run`

### Modelo acústico[¶](#modelo-acustico "Link permanente para este título")

* [KASR-1948] Melhorias gerais no modelo

  + [Dez 2022] Modelo genérico 8 kHz: `am-ptbr-8k-general-v8.2`
* [KASR-1739] Ajuste de parâmetros do modelo

  Fixa o parâmetro *dither*

  + [Abr 2019] Modelo genérico 8 kHz: `am-ptbr-8k-general-v8.1`
  + [Abr 2019] Modelo genérico 16 kHz: `am-ptbr-16k-general-v6.1`

### Modelo de fala livre[¶](#modelo-de-fala-livre "Link permanente para este título")

* [KASR-2035] Atualização das bases de texto e do vocabulário

  Contextualiza SLM para termos recentes, como "covid".

  + [Jan 2022] Modelo genérico 8 kHz: `slm-ptbr-general-v4.0-am-ptbr-8k-general-v8`
  + [Jan 2022] Modelo genérico 16 kHz: `slm-ptbr-general-v4.0-am-ptbr-16k-general-v6`
* [KASR-2042] Filtragem com palavras do vocabulário revisado

  Remoção de milhares de palavras incorretas do modelo de língua através de
  regras que incluem análise de acentos (diacríticos) e caracteres válidos,
  verificação ortográfica e comparação direta com um dicionário padrão.

  + [Jun 2021] Modelo genérico 8 kHz: `slm-ptbr-general-v3.0-am-ptbr-8k-general-v8`
  + [Ago 2021] Modelo genérico 16 kHz: `slm-ptbr-general-v3.0-am-ptbr-16k-general-v6`

### Gramática builtin[¶](#id1 "Link permanente para este título")

* [KASR-2037] Atualiza formato placa de carros 2020

  + [Fev 2021] Gramática genérica: `grammar.ptbr-builtin-1.2.1`

## Espanhol[¶](#espanhol "Link permanente para este título")

### Modelo acústico[¶](#id2 "Link permanente para este título")

* [KASR-1962] Modelos acústicos genéricos

  + [Ago 2020] Modelo genérico 8 kHz: `am-es-8k-general-v8`
  + [Abr 2019] Modelo genérico 16 kHz: `am-es-16k-general-v6.1`

### Modelo de fala livre[¶](#id3 "Link permanente para este título")

* [KASR-2129] Atualização das bases de texto e do vocabulário

  Contextualiza SLM para termos recentes, como "covid".

  + [Jul 2020] Modelo genérico 8 kHz: `slm-es-general-v3.0-am-es-8k-general-v8`
  + [Mar 2019] Modelo genérico 16 kHz: `slm-es-general-v3.0-am-es-16k-general-v6`
* [KASR-1962] Modelos de língua genéricos

  + [Jul 2020] Modelo genérico 8 kHz: `slm-es-general-v2.0-am-es-8k-general-v8`
  + [Mar 2019] Modelo genérico 16 kHz: `slm-es-general-v2.0-am-es-16k-general-v6`

### Gramática builtin[¶](#id4 "Link permanente para este título")

* [KASR-1207] Pacote genérico de gramáticas

  + [Dez 2018] Gramática genérica: `grammar.es-builtin-1.0.1`

## Inglês[¶](#ingles "Link permanente para este título")

### Modelo acústico[¶](#id5 "Link permanente para este título")

* [KASR-2048] Ajuste em arquivos de configuração dos instaladores

  Corrige caminho para 21.dat e 14.conf

  + [Set 2021] Modelo genérico 8 kHz: `am-en-8k-general-v8.1`
* [KASR-2048] Modelo acústico genérico

  + [Ago 2021] Modelo genérico 8 kHz: `am-en-8k-general-v8`

### Modelo de fala livre[¶](#id6 "Link permanente para este título")

* [KASR-2048] Ajuste em parâmetros de compatibilidade com a licença

  Corrige `model-id` do instalador

  + [Set 2021] Modelo genérico 8 kHz: `slm-en-general-v1.1-am-en-8k-general-v8.1`
* [KASR-2048] Ajuste em arquivos de configuração dos instaladores

  Corrige caminho para 21.dat e 14.conf

  + [Set 2021] Modelo genérico 8 kHz: `slm-en-general-v1.0-am-en-8k-general-v8.1`
* [KASR-2048] Modelo de língua genérico

  + [Ago 2021] Modelo genérico 8 kHz: `slm-en-general-v1.0-am-en-8k-general-v8`
