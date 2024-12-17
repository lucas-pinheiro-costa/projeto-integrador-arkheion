# CDU001. Criar Ficha de Personagem
- **Ator principal**: Usuário
- **Atores secundários**: ---
- **Resumo**: O usuário faz a sua ficha de personagem.
- **Pré-condição**: Estar logado
- **Pós-Condição**: ---

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 1 - Mostra a tela de  Personagem. |  
| 2 - Clica na opção de criação de personagem. | 2 - Mostra a tela de ficha em branco, indicando os pontos importantes a serem preenchidos futuramente. | 

## Fluxo Alternativo I - Usuário não logado.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1.1 - Entra na tela de personagem. | 1.1 - Mostra a tela de  Personagem. |  
| 1.2 - Clica na opção de criação de personagem. | 1.2 - Mostra a mensagem de erro, informando que é necessário estar logado para criar uma ficha.|
| 1.3 - Decide logar para continuar o processo de criação de ficha. | 1.3 - Redireciona para o caso de uso de logar usuário. | 
| 1.4 - Entra na tela de personagem. | 1.4 - Mostra a tela de  Personagem. |  
| 1.5 - Clica na opção de criação de personagem. | 1.5 - Mostra a tela de ficha em branco, indicando os pontos importantes a serem preenchidos futuramente. | 

## Fluxo Alternativo II - Edição após criação.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 1 - Mostra a tela de  Personagem. |  
| 2 - Clica na opção de criação de personagem. | 2 - Mostra a tela de ficha em branco, indicando os pontos importantes a serem preenchidos futuramente. | 
| 2.3 - Decide editar os dados e clica em algum espaço para edição. | 2.3 - Segue para o caso de uso de edição de ficha.


> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...