---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/install_procedure/acoustic_model.html"
title: "Instalação do modelo acústico — Documentação Reconhecimento de Fala 3.6.1"
---

# Instalação do modelo acústico — Documentação Reconhecimento de Fala 3.6.1

# Instalação do modelo acústico[¶](#instalacao-do-modelo-acustico "Link permanente para este título")

Para instalar o modelo acústico selecionado para a sua aplicação, execute o
instalador `am-VERSION.run`. Veja o exemplo a seguir utilizando o modelo para
o Português do Brasil:

```
$ sudo ./am-ptbr-8k-1.0.6-rc.run
Verifying archive integrity...  100%   All good.
Uncompressing am-ptbr-8k-1.0.6  100%

Installing acoustic model (AM) [am-ptbr-8k-1.0.6]
WARNING: Setting as default language package
Success!
```

O modelo acústico instalado torna-se o pacote de idioma *padrão* (mensagem:
`WARNING: Setting as default language package`), ou seja, todo reconhecimento
de fala usará este modelo acústico instalado.

Aviso

**Atualmente, o ASR consegue operar apenas com um modelo acústico
carregado**. Não é possível fazer reconhecimento de fala em Português e Espanhol
no mesmo ASR. Devem ser usadas duas instâncias de ASR, uma para cada idioma.

Caso deseje trocar o modelo acústico, por exemplo, para trocar de idioma ou de
taxa de amostragem do áudio, basta instalar o modelo acústico desejado,
reiniciar o ASR, e ele se tornará o modelo padrão usado no reconhecimento.

Aviso

Na instalação de um modelo acústico, certifique-se de que ele está liberado na
sua licença.

Caso deseje apenas instalar um modelo acústico sem torná-lo o pacote padrão,
execute o instalador passando a opção `--default false`, conforme o
exemplo seguinte:

```
$ sudo ./am-ptbr-8k-1.0.6-rc.run -- --default false
Verifying archive integrity...  100%   All good.
Uncompressing am-ptbr-8k-1.0.6  100%

Installing acoustic model (AM) [am-ptbr-8k-1.0.6]
Success!
```
