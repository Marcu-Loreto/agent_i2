---
source_url: "https://speechweb.cpqd.com.br/bio/docs/latest/source/programming/rest/index.html"
title: "API REST — Documentação Biometria de Voz 4.1.0"
---

# API REST — Documentação Biometria de Voz 4.1.0

# API REST[¶](#api-rest "Link permanente para este título")

A API REST permite uma integração simplificada com aplicações executando nos mais variados ambientes. O uso desta API requer que os áudios a serem processados já estejam disponíveis.

Aviso

O acesso à API REST é feito mediante o uso de um *token* de acesso.
Consulte a seção [Autenticação via token](../token.html#section-sl-token) para detalhes sobre como obter um *token*.

A tabela abaixo contém os endpoints disponíveis:

|  |  |  |
| --- | --- | --- |
| **Método** | **Endpoint** | **Descrição** |
| POST | [rest/v3/enroll](enroll.html#endpoint-rest-enroll) | Efetua um cadastro biométrico com um ou mais áudios do mesmo locutor. |
| POST | [rest/v3/verify](verify.html#endpoint-rest-verify) | Efetua a verificação biométrica através do upload de um ou mais áudios. |
