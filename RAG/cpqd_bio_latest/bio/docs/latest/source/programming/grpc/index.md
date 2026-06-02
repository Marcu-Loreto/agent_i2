---
source_url: "https://speechweb.cpqd.com.br/bio/docs/latest/source/programming/grpc/index.html"
title: "API gRPC — Documentação Biometria de Voz 4.1.0"
---

# API gRPC — Documentação Biometria de Voz 4.1.0

# API gRPC[¶](#api-grpc "Link permanente para este título")

Na API gRPC o serviço SpeakVerify atua como interface pública da solução de biometria por voz.
Este documento descreve a API disponibilizada através de GRPC+protobuf.

Aviso

O acesso a API gRPC é feito através do endereço <https://speechd.cpqd.com.br/bio/grpc/v3>, mediante o uso de um *token* de acesso.
Consulte a seção [Autenticação via token](../token.html#section-sl-token) para detalhes sobre como obter um *token*.

A tabela abaixo contém os endpoint disponíveis:

|  |  |
| --- | --- |
| **RPC** | **Descrição** |
| [Enroll](enroll.html#endpoint-grpc-enroll) | Efetua um cadastro biométrico com um ou mais áudios do mesmo locutor. |
| [Verify](verify.html#endpoint-grpc-verify) | Efetua uma verificação biométrica com um ou mais áudios do mesmo locutor. |

Para utilização dos serviços basta utilizar o modelo do protobuf a seguir:

> [`SpeakVerify`](../../../_downloads/1ea1ff0597337fc03fffbdb4586e2790/speakverify.proto)
