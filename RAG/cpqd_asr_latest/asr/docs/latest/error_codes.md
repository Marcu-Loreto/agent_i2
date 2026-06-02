---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/error_codes.html"
title: "Códigos de erro — Documentação Reconhecimento de Fala 3.6.1"
---

# Códigos de erro — Documentação Reconhecimento de Fala 3.6.1

# Códigos de erro[¶](#codigos-de-erro "Link permanente para este título")

A tabela abaixo apresenta os códigos de erro gerados pelo servidor ASR, e
registrados em log ou devolvidos nas respostas das APIs.

| **Código** | **Descrição** |
| --- | --- |
| ERR\_GENERIC | Erro genérico sem detalhamento |
| ERR\_INVALID\_ARGUMENT | Foi realizada uma chamada de função com argumentos inválidos |
| ERR\_BUFFER\_OVERFLOW | Memória insuficiente para executar a operação (Erro ao receber áudio maior que o espaço disponível no buffer) |
| ERR\_BAD\_ALLOC | Erro de alocação de memória |
| ERR\_INTERNAL\_ERROR | Erro interno não especificado |
| ERR\_INVALID\_STATE | Erros em sessões ativas - Estado inválido |
| ERR\_ENGINE\_NOT\_FOUND | Engine não encontrado |
| ERR\_RECOG\_CREATE | Erro ao criar o reconhecimento |
| ERR\_SESSION\_NOT\_FOUND | Sessão não encontrada |
| ERR\_PATH\_READ | Caminho inválido no arquivo de configuração |
| ERR\_ARG\_INVALID | Argumento inválido no arquivo de configuração |
| ERR\_FILE\_OPEN | Erro na abertura de arquivo |
| ERR\_RESULT | Erro ao gerar resultado do reconhecimento |
| ERR\_NO\_ACTIVE\_LM | Nenhum modelo da língua foi ativado para reconhecimento |
| ERR\_MAX\_LICENSES | Erro ao atingir a quantidade máxima de licenças permitidas |
| ERR\_LIC\_NOT\_FOUND | Arquivo de licença não encontrado |
| ERR\_LIC\_PARSER | Erro na leitura do arquivo de licença |
| ERR\_LIC\_EXPIRATION | Data da licença expirou |
| ERR\_LIC\_UNAUTHORIZED | Execução não autorizada pela licença usada |
| ERR\_LIC\_HARD\_INFO | Máquina usada não é autorizada pela licença |
| ERR\_NOT\_LISTENING\_AUDIO | Erro ao receber áudio quando a sessão não está em LISTENING |
| ERR\_BUSY | Estado em que a sessão não permite mudar o valor de um parâmetro |
| ERR\_INVALID\_PARAMETER | Parâmetro não existe ou não pode ser mudado o seu valor |
| ERR\_INVALID\_PARAMETER\_VALUE | Valor fornecido não é válido para o parâmetro |
| ERR\_CONFIG\_NOT\_FOUND | Objeto de configuração não encontrado |
| ERR\_NO\_DATA | Dado requisitado não está disponível |
| ERR\_NO\_ROOT\_RULE | Gramática não declarou regra raiz |
| ERR\_LM\_TYPE | Tipo de modelo da língua não é válido para esta operação. |
| ERR\_INTERP\_NOT\_FOUND | Interpretação requisitada não existe |
| ERR\_NO\_LICENSE\_FOR\_LM | Modelo da língua usado no reconhecimento não é autorizado pela licença |
| ERR\_LM\_NOT\_FOUND | Modelo da língua indicado não foi encontrado |
| ERR\_REQUIRED\_AM\_NOT\_LOADED | Modelo da língua usado requer um modelo acústico que não está carregado |
| ERR\_CORRUPTED\_LM | Modelo da língua indicado está corrompido |
| ERR\_LIC\_SRV\_GENERIC | Não foi possível se registrar no servidor de licenças |
| ERR\_LIC\_SRV\_CONNECTION | Não foi possível se conectar ao servidor de licenças |
| ERR\_LIC\_SRV\_EXPIRED\_LIC\_ID | Validade do ID da licença usado expirou |
| ERR\_LIC\_SRV\_INVALID\_LIC\_ID | ID da licença não é válido |
| ERR\_LIC\_SRV\_NOT\_AVAILABLE | Não é possível alocar os recursos requisitados pois a quantidade permitida pela licença já foi atingida |
| ERR\_LIC\_SRV\_MAX\_CHANNELS | Não é possível alocar os recursos requisitados pois ela ultrapassa a quantidade disponível |
| ERR\_LIC\_SRV\_UNREGISTER | Não foi possível liberar os recursos alocados no servidor de licenças |
| ERR\_UNAUTHORIZED\_FEAT | Funcionalidade requisitada não autorizada (disponível apenas para operação em nuvem). |
