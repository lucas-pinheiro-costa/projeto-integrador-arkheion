# CDU003. Excluir Ficha de Personagem.

- **Ator principal**: Jogador
- **Atores secundários**: ---
- **Resumo**: O usuário exclui uma ficha de personagem.
- **Pré-condição**: Estar logado; ter uma ficha já feita.
- **Pós-Condição**: ---

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela de personagem. | 1 - Mostra a tela de  Personagem. |  
| 2 - Clica na opção de excluir ficha de personagem. | 2 - Mostra a tela pedindo confirmação se deseja realmente excluir a ficha, pedindo confirmação de senha. |
| 3 - Insere os dados e prossegue com a ação de exclusão. | 3 - Mostra que a ficha foi excluida com sucesso. | 

## Fluxo Alternativo I - Senha incorreta.
| Ações do ator | Ações do sistema |
| :-----------------: |:-----------------: | 
| 11. - Entra na tela de personagem. | 1.1 - Mostra a tela de  Personagem. |  
| 1.2 - Clica na opção de excluir ficha de personagem. | 1.2 - Mostra a tela pedindo confirmação se deseja realmente excluir a ficha, pedindo confirmação de senha. |
| 1.3 - Insere os dados incorretamente. | 1.3 - Envia um aviso de senha incorreta, pedindo para que tente novamente. A ação se repete até que os dados sejam inseridos corretamente. |
| 1.4 - Insere os dados e prossegue com a ação de exclusão. | 1.4 - Mostra que a ficha foi excluida com sucesso. | 

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...