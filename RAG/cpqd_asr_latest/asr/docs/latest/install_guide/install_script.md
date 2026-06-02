---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/install_guide/install_script.html"
title: "Instalação pelo script — Documentação Reconhecimento de Fala 3.6.1"
---

# Instalação pelo script — Documentação Reconhecimento de Fala 3.6.1

# Instalação pelo script[¶](#instalacao-pelo-script "Link permanente para este título")

Para utilização do script, é necessário ter os pacotes para instalação no servidor, que serão enviados pela equipe de suporte, junto com o script de instalação do ASR.

**1) Baixe os instaladores em um diretório, dê permissão no script**

**2) Altere a linha abaixo, inserindo o ID da licença e o número de canais**

Substitua pelos valores corretos da sua instalação.

**Exemplo:**

```
#Instalação do motor de reconhecimento
sudo ./cpqd-asr-engine-ubuntu-22.04.run -- --license ABABABA --channels 1
```

Por default, a instalação do fala livre está comentada no script. Se houve a contratação, é necessário retirar o comentário da linha abaixo, para a instalação ocorrer com sucesso.

**Exemplo:**

```
#Instalação do fala livre
sudo ./slm-ptbr-general-v3.0-am-ptbr-8k-general-v8.run
```

Se a aplicação usará as gramáticas builtin, é necessário retirar o comentário da linha abaixo para a instalação, conforme abaixo:

```
#Instalação das gramáticas buitin
sudo ./grammar-ptbr-builtin-1.2.1.run
```

Salve o script e execute no mesmo diretório que se encontra os instaladores. Veja o exemplo:

Aviso

O script deve ser executado como root.

```
./install_asr.sh
```

Se houver inconsistência, o erro será apresentado e o script será interrompido.
