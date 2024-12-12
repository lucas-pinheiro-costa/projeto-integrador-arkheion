# CDU001. Criar Ficha de Personagem
- **Ator principal**: Jogador
- **Atores secundários**: ---
- **Resumo**: O usuário faz a sua ficha de personagem.
- **Pré-condição**: Estar logado
- **Pós-Condição**: A ficha é criada e salva na conta do jogador.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 2 - Mostra a tela de  Personagem. |  
| 3 - Clica na opção de "Criar personagem". | 4 - Mostra a tela de ficha em branco, indicando os pontos importantes a serem preenchidos futuramente. | 

## Fluxo Alternativo I - Usuário não logado.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 3.1 - Clica na opção de criação de personagem. | 4.1 - Mostra a mensagem de erro, informando que é necessário estar logado para criar uma ficha.|
| 5.1 - Decide logar para continuar o processo de criação de ficha. | 6.1 - Redireciona para o caso de uso de logar usuário. | 

## Fluxo Alternativo II - Edição após criação.
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 3.2 - Clica na opção de criação de personagem. | 4.2 - Mostra a tela de ficha em branco, indicando os pontos importantes a serem preenchidos futuramente. | 
| 5.2 - Decide editar os dados e clica em algum espaço para edição. | 6.2 - Segue para o caso de uso de edição de ficha.


> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...
