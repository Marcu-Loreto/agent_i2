---
source_url: "https://speechweb.cpqd.com.br/trd/docs/3.13.0/api_rest/config/token.html"
title: "Criação de Token de autenticação — Documentação Transcrição de Diálogos 3.13.0"
---

# Criação de Token de autenticação — Documentação Transcrição de Diálogos 3.13.0

# Criação de Token de autenticação[¶](#criacao-de-token-de-autenticacao "Link permanente para este título")

Nota

O envio do token é apenas necessário para acesso SaaS.

Agora para acessar as APIs do transcritor de diálogos será necessário enviar junto as requisições um **token** de acesso a
partir do cabeçalho Authentication do protocolo HTTP em formato Bearer.

Para **criar** esse **token** o usuário deve possuir um usuário e senha
fornecidos pelo CPQD. Em posse dessas credenciais o usuário deve fazer uma requisição ao nosso servidores de licença para
que o token de acesso possa ser gerado, seguindo o exemplo abaixo:

**Exemplos da criação do token:**

> ```
> curl --location --request POST 'https://<SL_URL>' \
>  --header 'Authorization: Basic Z0dLaUU1ZkMwY3FNN05ON3pEZTBRaDdjOm9NTGVGaVVVMT'
> ```

Note que a *SL\_URL* será fornecida em conjunto com as credenciais, além disso essas credenciais devem seguir o formato Basic
como definido na [RFC 7617](https://datatracker.ietf.org/doc/html/rfc7617/).
