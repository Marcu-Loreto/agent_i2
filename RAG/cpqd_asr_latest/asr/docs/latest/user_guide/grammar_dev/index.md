---
source_url: "https://speechweb.cpqd.com.br/asr/docs/latest/user_guide/grammar_dev/index.html"
title: "Escrevendo gramáticas — Documentação Reconhecimento de Fala 3.6.1"
---

# Escrevendo gramáticas — Documentação Reconhecimento de Fala 3.6.1

# Escrevendo gramáticas[¶](#escrevendo-gramaticas "Link permanente para este título")

Este manual descreve os procedimentos necessários para escrever, compilar,
testar, e implantar gramáticas usando a biblioteca de reconhecimento automático
de fala do CPQD. Aqui são apresentados detalhes de implementação que afetam o
desenvolvimento de gramáticas, assim como referências para documentos
auxiliares. Este manual também detalha como utilizar as ferramentas
auxiliares de gramática que acompanham a biblioteca de reconhecimento de fala
do CPQD.

Este manual foi composto para desenvolvedores que já possuam alguma
experiência prévia com escrita e implantação de gramáticas. Não se pretende
aqui oferecer um guia introdutório ao assunto, ou um tutorial.
Serão fornecidas, ao longo do texto, referências a documentos relacionados
relevantes à compreensão do texto sempre que necessário.

As gramáticas aceitas pela biblioteca de reconhecimento de fala do CPQD seguem
a especificação [SRGS](https://www.w3.org/TR/speech-grammar/)
(*Speech Recognition Grammar Specification*) do
W3C, de 16 de março de 2004. O texto deste manual se refere a essa
especificação como «especificação SRGS», ou simplesmente «a especificação», e a
gramáticas escritas em conformidade com ela, como «gramáticas SRGS».
Este manual não se propõe a explicar a especificação; conhecê-la é um
pré-requisito para a leitura do restante deste documento, e recomenda-se que o
leitor consulte o site do W3C para se familiarizar com as construções definidas
na especificação e os comportamentos esperados.

* [Sintaxe e recursos disponíveis](syntax.html)
  + [Gramáticas SRGS](syntax.html#gramaticas-srgs)
  + [Regras especiais](syntax.html#regras-especiais)
  + [Metadados XML](syntax.html#metadados-xml)
  + [Elemento XML <token>](syntax.html#elemento-xml-token)
  + [Aspas duplas](syntax.html#aspas-duplas)
  + [Referências a gramáticas externas](syntax.html#referencias-a-gramaticas-externas)
  + [Léxicos definidos pelo usuário](syntax.html#lexicos-definidos-pelo-usuario)
  + [Palavras e nomes de regras](syntax.html#palavras-e-nomes-de-regras)
  + [Extensões de arquivos e *media types*](syntax.html#extensoes-de-arquivos-e-media-types)
  + [Codificações de caracteres](syntax.html#codificacoes-de-caracteres)
  + [Tratamento de palavras](syntax.html#tratamento-de-palavras)
* [Trabalhando com léxicos](lexicons.html)
  + [Léxicos e pronúncias das palavras](lexicons.html#lexicos-e-pronuncias-das-palavras)
  + [Criando léxicos do usuário](lexicons.html#criando-lexicos-do-usuario)
  + [Léxicos em gramáticas externas](lexicons.html#lexicos-em-gramaticas-externas)
  + [Trabalhando com léxicos binários](lexicons.html#trabalhando-com-lexicos-binarios)
  + [Avaliando pronúncias de palavras](lexicons.html#avaliando-pronuncias-de-palavras)
* [Interpretação semântica](sema.html)
  + [Interpretação literal](sema.html#interpretacao-literal)
  + [Interpretação com scripts](sema.html#interpretacao-com-scripts)
