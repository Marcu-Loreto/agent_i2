---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/ProgrammingGuide/Engine/Java/JavaInterface/VoiceInfo/getAge.html"
title: "getAge — Documentação Texto Fala 26.5.0"
---

# getAge — Documentação Texto Fala 26.5.0

# getAge[¶](#getage "Link permanente para este título")

Retorna um indicador da idade aproximada da voz.

```
public VoiceAge getAge()
```

Retorna um valor da enumeração **VoiceAge** indicando a idade. Os valores válidos são:

ANY
:   Indica que a voz não possui uma idade específica.

CHILD
:   Até 12 anos de idade.

TEENAGER
:   Entre 13 e 18 anos de idade.

YOUNG\_ADULT
:   Entre 19 e 40 anos de idade.

MIDDLE\_ADULT
:   Entre 41 e 60 anos de idade.

OLDER\_ADULT
:   Mais de 61 anos de idade.

NEUTRAL
:   A idade não se aplica (e.g. uma voz robótica).
