---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/InstallationGuide/Installation/Protection.html"
title: "Mecanismo de Proteção — Documentação Texto Fala 26.5.0"
---

# Mecanismo de Proteção — Documentação Texto Fala 26.5.0

# Mecanismo de Proteção[¶](#mecanismo-de-protecao "Link permanente para este título")

O **Texto Fala** comunica-se via TCP/IP com um servidor na internet para efetuar validações da licença. Toda comunicação é feita através de um canal seguro. Este mecanismo oferece uma série de vantagens:

Licenças flutuantes
:   Permite distribuir as sessões contratadas em diversos ambientes conforme necessário. Com isso, você pode escolher quantas sessões/canais estarão disponíveis em cada máquina do seu *cluster* ou utilizar todos os recursos numa única máquina.

Facilidade na manutenção
:   Caso precise substuir máquinas executando o **Texto Fala**, você pode instalar o produto em outro equipamento ou clonar uma máquina virtual existente. Uma vez que a aplicação seja finalizada na máquina antiga, os recursos estarão disponíveis para a nova instância.

Centralização
:   Numa instalação local do servidor de licenças é possível ativar múltiplas instalações do **Texto Fala** e do **Reconhecimento de Fala**.

O CPQD disponibiliza uma instância do servidor de licenças na internet. Para utilizar essa opção, é preciso que a máquina onde está instalado o **Texto Fala** possua acesso á internet no endereço `https://sl.cpqd.com.br` (através da porta 443).

## Política de privacidade[¶](#politica-de-privacidade "Link permanente para este título")

O **Texto Fala** utiliza um canal seguro para transmitir informações sobre a instalação (e.g. versão, vozes disponíveis, identificador da licença) e informações anônimas sobre o ambiente operacional (e.g. nome e versão do sistema operacional, quantidade de memória, poder de processamento). O **Texto Fala** *nunca* transmite informações pessoais ou dados do usuário.
