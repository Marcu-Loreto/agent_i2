---
source_url: "https://speechweb.cpqd.com.br/bio/docs/latest/source/programming/rest/messages.html"
title: "Mensagens — Documentação Biometria de Voz 4.1.0"
---

# Mensagens — Documentação Biometria de Voz 4.1.0

# Mensagens[¶](#mensagens "Link permanente para este título")

## BiometricConfig[¶](#biometricconfig "Link permanente para este título")

Parâmetros de configuração comuns da verificação e cadastro. Todos os campos são opcionais.

min\_utterances
:   **uint32** - Define o número mínimo de enunciados que devem ser transmitidos para efetuar a operação biométrica.

    > O valor padrão é `1` e poderá ser definido entre `1` até `20`. Se esse limiar não for atingido, a operação encerra com erro.

max\_utterances
:   **uint32** - Define o número máximo de enunciados que o serviço aceitará. Ao atingir esse limite, o serviço responderá uma decisão **diferente** de `undecided`.

    > O valor será de 1 até 20, e será maior ou igual ao valor de `min_utterances`. O valor padrão é o mesmo valor de `min_utterances`. Se a quantidade de enunciados ultrapassar este valor, o comportamento resultante é definido por **max\_constraint\_behavior**.

min\_speech
:   **uint32** - Duração mínima, em milissegundos, de fala. O valor será de `1000` até `120000`. O valor padrão é `1000`. Se esse limiar não for atingido, a operação encerra com erro.

max\_speech
:   **uint32** - Duração máxima, em milissegundos, de fala. O valor será de `1000` até `120000`, e não deve ser inferior ao valor de `min_speech`. O valor padrão é `120000`. Se esse limiar não for atingido, o comportamento resultante é definido por **max\_contraint\_behavior**.

max\_constraint\_behavior
:   **string** - Indica o comportamento quando os valores definidos por `max_utterances` e/ou `max_speech` forem ultrapassados. O valor padrão é `trim`. Os valores válidos são:

    trim
    :   Descarta o áudio excedente para que o total aproxime-se do limite superior e o processo continua normalmente (sem erro);

    abort
    :   Aborta todo o processo e retorna um erro para a aplicação.

end\_silence
:   **uint32** - Duração de um silêncio, em milissegundos, para que seja considerado como final de fala. O silêncio de final de fala define o ponto onde o áudio poderá ser cortado para gerar um [enunciado](../conceitos.html#conc-audiosenunciados). O valor padrão é 250 e pode ser definido entre `10` a `2000`.

logging\_tag
:   **string** - Tag a ser inserida nos logs do serviço para rastreio de requisições. O valor será uma string contendo até 32 caracteres e os caracteres válidos são: letras (não acentuadas), números, traços (-) e sublinhas (\_).

account\_tag
:   **string** - Tag a ser inserida no registro de tarifação, permitindo segregar o consumo em categorias. O valor será uma string contendo até 32 caracteres e os caracteres válidos são: letras (não acentuadas), números, traços (-) e sublinhas (\_).

## UtteranceInfo[¶](#utteranceinfo "Link permanente para este título")

Informações sobre os enunciados identificados nos áudios fornecidos pela aplicação.

audio\_counter
:   **uint32** - Contador de áudios, indicando a qual áudio de entrada que o enunciado corresponde. O primeiro áudio de entrada é representado pelo valor 0 (zero) e o valor é incrementado a cada áudio.

utterance\_duration
:   **uint32** - Duração total do enunciado, em milissegundos.

utterance\_counter
:   **uint32** - Identificador do enunciado. O primeiro enunciado é representado pelo valor 0 (zero) e o valor é incrementado a cada enunciado originado do mesmo áudio. A contagem reinicia para cada áudio de entrada.

ignored
:   **boolean** - Indica se o enunciado foi ignorado (`true`) ou não (`false`) durante o processamento da operação.

ignore\_cause
:   **string** - Caso o valor do campo `is_ignored` seja `true`, este campo indica o motivo pelo qual o enunciado foi ignorado.

start\_time
:   **uint32** - Marcação temporal do início da fala, em milissegundos, relativo ao áudio de entrada.

end\_time
:   **uint32** - Marcação temporal do fim da fala, em milissegundos, relativo ao áudio de entrada.

## VerificationRequest[¶](#verificationrequest "Link permanente para este título")

Parâmetros exclusivos da requisição de verificação biométrica.

repository\_uri
:   **string** - URL do repositório biométrico.

scenario
:   **string** - Identificador único do cenário, incluindo o modelo. Deve seguir os critérios definidos em [Cenário](../conceitos.html#section-conceitos).

user\_ids
:   **repeated string** - Lista de identificadores de usuário que devem ser verificados com os áudios fornecidos pela aplicação. Os identificadores devem ser informados como um valores decimais positivos de até 63-bits. Podem ser indicados de 1 até 128 identificadores. Serão retornados resultados individuais para cada um destes usuários.

media\_type
:   **string** - Formato do áudio, conforme especificado em Formatos de áudio. O valor padrão é auto.

verification\_threshold
:   **float** - Limiar de aceitação. Se o score da verificação for maior ou igual a este limiar, a decisão será ACCEPTED, caso contrário será REJECTED. Caso não seja informado, a decisão permanece UNDECIDED.

configuration
:   [BiometricConfig](#rest-biometricconfig) - Parâmetros de configuração da verificação.

## VerificationResponse[¶](#verificationresponse "Link permanente para este título")

Parâmetros de uma resposta de verificação biométrica.

transaction\_id
:   **string** - Identificador único da transação. Contém um valor decimal positivo de 63-bits.

results
:   repeated [ResultInfo](#rest-resultinfo) - Lista de objetos contendo os resultados das verificações biométricas. Haverá uma entrada para cada usuário indicado na requisição.

utterances
:   repeated [UtteranceInfo](#rest-utteranceinfo) - Lista de objetos contendo informações sobre os enunciados identificados nos áudios fornecidos pelo usuário. Este campo pode estar vazio ou ser omitido caso nenhum áudio tenha sido processado.

## EnrollmentRequest[¶](#enrollmentrequest "Link permanente para este título")

Parâmetros de uma requisição de cadastro biométrico.

repository\_uri
:   **string** - URL do repositório biométrico.

scenario
:   **string** - Identificador único do cenário, incluindo o modelo. Deve seguir os critérios definidos em [Cenário](../conceitos.html#section-conceitos).

user\_id
:   **string** - Identificador único de usuário, caso a operação deva atualizar um voiceprint existente. O identificador deve ser informado como um valor decimal positivo de até 63-bits. Se fornecido, mas nenhum voiceprint existir no cenário indicado, um erro será retornado. Se omitido, um novo voiceprint será criado.

media\_type
:   **string** - Formato do áudio, conforme especificado em Formatos de áudio. O valor padrão é auto.

enrollment\_threshold
:   **float** - Limiar de aceitação ao comparar os áudios fornecidos no cadastro. Se o score calculado durante o cadastro for maior ou igual a este limiar, o voiceprint do usuário será criado ou atualizado. Caso contrário a operação de cadastro resultará em erro. Se nenhum limiar for especificado, o cadastro sempre será efetuado.

    Para mais informações, consulte o campo `score` de [EnrollmentResponse](#rest-enrollmentresponse).

## EnrollmentResponse[¶](#enrollmentresponse "Link permanente para este título")

Resultado de um cadastro biométrico.

transaction\_id
:   **string** - Identificador único da transação.

user\_id
:   **string** - Identificador único do usuário. Se a operação foi de atualização, este identificador será igual ao informado no campo `user_id` de [EnrollmentRequest](#rest-enrollmentrequest).

user\_status
:   [ModificationStatus](#rest-modificationstatus) - Indica o estado de modificação do usuário.

voiceprint\_status
:   [ModificationStatus](#rest-modificationstatus) - Indica o estado de modificação do voiceprint.

score
:   **float** - Score de cadastro, resultante da comparação entre os áudios fornecidos no cadastro. No caso de uma atualização, também considera o voiceprint anterior. Este valor pode ser utilizado para detectar casos onde áudios de diferentes locutores são fornecidos.

    Para mais informações, consulte o campo `enrollment_threshold` em [EnrollmentRequest](#rest-enrollmentrequest).

utterances
:   repeated [UtteranceInfo](#rest-utteranceinfo) - Lista de objetos contendo as informações sobre cada enunciado processado.

decision
:   [Decision](#rest-decision) - Decisão do cadastro biométrico. Se o limiar não foi informado ou ocorreu algum erro, esta campo será preenchido com UNDECIDED.

detail
:   [ResultDetail](#rest-resultdetail) - Detalhes sobre os resultados parciais que compõem a decisão final.

## ResultInfo[¶](#resultinfo "Link permanente para este título")

Resultado de verificação biométrica de um usuário específico.

user\_id
:   **string** - Identificador único do usuário ao qual o resultado se refere.

score
:   **float** - Score obtido considerando todos os áudios. Em caso de erro, será preenchido com 0 (zero), valor padrão para o campo.

decision
:   [Decision](#rest-decision) - Decisão da verificação ou cadastro biométrico. Em caso de erro, será preenchido com `UNDECIDED`.

detail
:   [ResultDetail](#rest-resultdetail) - Detalhes sobre os resultados parciais que compõem a decisão final.

error
:   [ErrorInfo](#rest-errorinfo) - Informações sobre um erro na operação com o usuário indicado. Seu valor padrão é vazio em caso de sucesso.

## ConstraitBehavior[¶](#constraitbehavior "Link permanente para este título")

Enumeração com os comportamentos da solução quando a quantidade de áudio recebido exceder os limites. O áudio excedente consiste nos enunciados que vierem depois que max\_utterances e/ou max\_speech forem ultrapassados.

TRIM
:   Descarta o áudio excedente para que o total aproxime-se do limite superior e o processo continua normalmente (sem erro).

ABORT
:   Aborta todo o processo e retorna um erro para a aplicação.

## Decision[¶](#decision "Link permanente para este título")

Enumeração com as decisões de verificação biométrica.

ACCEPTED
:   O score obtido na verificação é maior ou igual ao limiar e não foi detectada fraude.

REJECTED
:   O score obtido na verificação é menor que o limiar ou foi detectada fraude.

UNDECIDED
:   Não foi definido um limiar de aceitação e não foi detectada fraude.

## ErrorInfo[¶](#errorinfo "Link permanente para este título")

Reúne informações sobre um erro relacionado a uma operação biométrica.

code
:   **uint32** - Código de erro. Se a operação foi executada com sucesso, o valor zero será retornado.

message
:   **string** - Mensagem de erro. Se a operação foi executada com sucesso, nenhuma mensagem será retornada.

## ResultDetail[¶](#resultdetail "Link permanente para este título")

Detalhes sobre os resultados parciais que compõem a decisão final.

biometric\_decision
:   [Decision](#rest-decision) - Decisão considerando apenas o resultado da verificação ou cadastro biométrico. Em caso de erro, será preenchido com `UNDECIDED`.

antispoofing\_decision
:   [AntispoofingDecision](#rest-antispoofingdecision) - Decisão considerando apenas o anti-spoofing. Em caso de erro, será preenchido com `UNDECIDED`.

## AntispoofingDecision[¶](#antispoofingdecision "Link permanente para este título")

Detalhamento da decisão do anti-spoofing.

antispoofing\_decision
:   Apresenta o resultado da análise de anti-spoofing:

    * UNDECIDED - ocorre caso ocorra erro na execução do anti-spoofing;
    * ACCEPTED - indica que após análise do audio o mesmo foi rejeitado;
    * REJECTED - indica que após análise do audio o mesmo foi rejeitado;

antispoofing\_reason
:   Indica o motivo da rejeição. Caso a decisão seja `ACCEPTED` ambos parâmetros retornarão o valor false.

    * synthetic\_rejection - **boolean** - Se true indica que o audio avaliado é sintético;
    * history\_rejection - **boolean** - Se true indica que o audio avaliado é um replay;

    Embora ambos motivos possam ocorrer, o motivo de rejeição considerado será o da primeira análise finalizada como true.
    :   Caso o primeiro audio do cadastro seja rejeitado pelo anti-spoofing o resultado do cadastro biométrico será de erro e o motivo será retornado juntamente com a mensagem de erro.

## ModificationStatus[¶](#modificationstatus "Link permanente para este título")

Enumeração com os estados de modificação de uma entidade.

UNCHANGED
:   Nenhuma modificação foi realizada.

CREATED
:   Uma entidade foi criada.

UPDATED
:   Uma entidade foi atualizada/modificada.
