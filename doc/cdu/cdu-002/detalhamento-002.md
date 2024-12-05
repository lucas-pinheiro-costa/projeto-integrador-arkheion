# CDU001. Editar Ficha de Personagem
- **Ator principal**: Jogador
- **Atores secundários**: ---
- **Resumo**: O usuário edita a sua ficha de personagem.
- **Pré-condição**: Estar logado; ter a ficha criada.
- **Pós-Condição**: ---

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 1 - Mostra a tela de  Personagem. |  
| 2 - Escolher a ficha desejada para edição. | 2 - Mostra a tela de ficha. | 
| 3 - Escolhe qual campo deseja editar: Informações básicas, ataques, habilidades, magias(se houver), equipamentos ou descrição. | 3 - Mostra o que pode ser editado.
| 3 - Adiciona as informações editadas. | 3 - Mostra a ficha preenchida com os dados fornecidos. | 

## Fluxo Alternativo I - Ficha de nível diferente do 1.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1.1 - Entra na tela de personagem. | 1 - Mostra a tela de  Personagem. |  
| 1.2 - Escolher a ficha desejada para edição. | 1.2 - Mostra a tela de ficha. | 
| 1.3 - Escolhe editar o nível e coloca um nível diferente do 1. | 1.3 - Mostra a ficha atualizada de acordo com o número fornecido e opções para a escolha de poderes dispoíveis ao nível correspondente ao informado. | 
| 1.4 - Escolhe os poderes, habilidades ou magias relativas a cada nível informado.  | 1.4 - Mostra a ficha preenchida com os dados fornecidos. | 

## Fluxo Alternativo II - Nível informado inválido.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 2.1 - Entra na tela de personagem. | 2.1 - Mostra a tela de  Personagem. |  
| 2.2 - Escolher a ficha desejada para edição. | 2.2 - Mostra a tela de ficha. | 
| 2.3 - Escolhe editar o nível e informa um número fora do limite de 1-20, ou um caracter não numérico. | 2.3 - Mostra uma mensagem de erro, informando para escolher um número valido ou apenas caracteres numéricos. | 
| 2.4 - Escolhe um nível válido  | 2.4 - Mostra a ficha preenchida com os dados fornecidos, caso o nível informado for diferente de "1", inicia o Fluxo Alternativo I. |   

## Fluxo Alternativo III - Atributos inválidos.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 3.1 - Entra na tela de personagem. | 3.1 - Mostra a tela de  Personagem. |  
| 3.2 - Escolher a ficha desejada para edição. | 3.2 - Mostra a tela de ficha. | 
| 3.3 - Escolhe editar os atributos e informa um número que ultrapasse a quantidade permitida de acordo com a distribuição de pontos disponível, ou um carácter não numérico. | 3.3 - Mostra uma mensagem de erro, informando para escolher um número válido ou apenas caracteres numéricos. | 
| 3.4 - Informa os atributos válidos  | 3.4 - Mostra a ficha preenchida com os dados fornecidos, caso o nível informado for diferente de "1", inicia o Fluxo Alternativo I. |   

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...