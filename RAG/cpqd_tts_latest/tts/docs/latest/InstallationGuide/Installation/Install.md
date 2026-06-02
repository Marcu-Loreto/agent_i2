---
source_url: "https://speechweb.cpqd.com.br/tts/docs/latest/InstallationGuide/Installation/Install.html"
title: "Instalação da Engine — Documentação Texto Fala 26.5.0"
---

# Instalação da Engine — Documentação Texto Fala 26.5.0

# Instalação da Engine[¶](#instalacao-da-engine "Link permanente para este título")

O instalador da engine do **Texto Fala** está localizado no diretório raiz do pacote de instalação. Certifique-se de executar o instalador autenticado com um usuário com permissões administrativas (i.e. usuário *root* GNU/Linux ou *Administrador* no Windows).

* Baixe os arquivos de instalação a partir da URL provida pelo CPQD;
* No terminal (GNU/Linux) ou prompt de comando (Windows), acesse o diretório de instalação e execute o comando conforme indicado nas instruções fornecidas pelo CPQD (via *e-mail*).

Caso o processo de instalação seja interrompido com alguma mensagem de erro, entre em contato com o Suporte do CPQD ([suporte\_ii@cpqd.com.br](mailto:suporte_ii%40cpqd.com.br)) para obter maiores informações.

Nota

Certifique-se de que o diretório onde deseja instalar o produto esteja vazio. **Nunca** utilize um diretório que já contenha outra instalação do produto.

Aviso

Para algumas vozes temos o dicionário específico para uso de interrogativas (**\*.question**). Ele é um dicionário opcional e somente é enviado via solicitação do cliente. Uma vez inserido no pacote de instalação do **Texto Fala**, ele passa a ser utilizado.

## Procedimento de teste[¶](#procedimento-de-teste "Link permanente para este título")

Após instalar a engine, é recomendado executar o programa de exemplo para verificar se a instalação está correta.

O código fonte e os compilados do programa **exemplo** estão disponíveis publicamente no [GitHub](https://github.com/CPqD/tts-examples-c/). Baixe o arquivo a partir de <https://github.com/CPqD/tts-examples-c/releases/tag/v4.11-V1> para o ambiente desejado e descompacte-o no diretório de instalação. O programa exemplo usa um texto padrão para síntese, para alterá-lo crie um arquivo chamado **example.txt** e inclua o texto desejado.

O programa de testes deve ser executado em linha de comando da seguinte maneira:

* GNU/Linux
* Windows

```
# cd <diretório de instalação do produto>
# ./example_tts .
```

```
# cd <diretório de instalação do produto>
# example_tts.exe .
```

Observações:

* Crie o arquivo **example.txt** para alterar o texto utilizado no teste;
* Aguarde alguns segundos; este aplicativo carregará a biblioteca dinâmica **libcpqdtts** e executará as funções definidas nela;
* Verifique se foram criados arquivos do tipo **wav** no diretório de instalação do **Texto Fala**.

Nota

Se ocorrer o erro `Biblioteca MSVCR120.dll ou MSVCP120.dll não encontrada` ao executar o programa exemplo ou outro programa que utilize o **Texto Fala**, deve-se instalar o pacote de distribuição do [Visual Studio 2013](https://support.microsoft.com/en-us/help/3179560/update-for-visual-c-2013-and-visual-c-redistributable-package). O instalador do pacote de distribuição pode ser encontrado no pacote de instalação da engine do **Texto Fala** com o nome `VC_redist.x64.exe` (Windows 64-bits).

Cumpridas estas etapas, o **Texto Fala** estará pronto para utilização. Caso deseje mudar alguma configuração da engine do **Texto Fala**, consulte a seção [Configuração](../Configuration.html#section-configuration) .

Para obter um ótimo resultado no uso do **Texto Fala**, consulte a seção [Formatação](../../TextFormat/Formatting.html#chapter-08-formatting) sobre a formatação do texto de entrada e o uso de *tags SSML*.

Aviso

Certifique-se que o acesso ao [servidor de licenças](Protection.html#section-licenseserver) esteja liberado durante todo o tempo de uso do produto, caso contrário o **Texto Fala** deixará de funcionar.

## Múltiplas instalações[¶](#multiplas-instalacoes "Link permanente para este título")

A instalação de mais de uma versão da engine do **Texto Fala** é possível, porém não recomendada. Ainda que haja mais de uma instalação na máquina, não é possível utilizar múltiplas instâncias do produto. Isso também vale para múltiplas instâncias de uma mesma instalação.

Além disso, não utilize componentes de uma instalação em conjunto com componentes de outra, por exemplo, copiar bibliotecas dinâmicas ou arquivos de dados de uma instalação para outra. Esse tipo de operação pode resultar em erro.
