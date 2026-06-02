---
source_url: "https://speechweb.cpqd.com.br/trd/docs/3.13.0/api_rest/config/header_validation.html"
title: "Cabeçalho de validação de requisição — Documentação Transcrição de Diálogos 3.13.0"
---

# Cabeçalho de validação de requisição — Documentação Transcrição de Diálogos 3.13.0

# Cabeçalho de validação de requisição[¶](#cabecalho-de-validacao-de-requisicao "Link permanente para este título")

O transcritor de diálogos fornece um mecanismo de dupla validação para uma melhor garantia da qualidade e integridade
de áudios enviados. O usuário pode fornecer uma hash md5 a partir do cabeçalho **Content-MD5** como descrito no exemplo abaixo.

O algoritmo é descrito com mais detalhes em [RFC 1321](https://www.ietf.org/rfc/rfc1321/).

**Exemplo:**

> ```
> curl --location --request POST 'http://localhost:8000/trd/v3/job/create' \
>  --header 'content-md5: 18eef3c06a975dc8cd1adad4ae662824'
> ```
