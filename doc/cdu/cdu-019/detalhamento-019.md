# CDU-007. Excluir Mesa de Jogo

- **Ator principal**: Mestre (dono da mesa)
- **Atores secundários**: ---
- **Especificado por**: Agnes Barbosa
- **Resumo**: O dono da mesa exclui uma mesa de jogo e todos os dados associados a ela (participantes e combate).
- **Pré-condição**: Estar logado; ser o dono da mesa; a mesa já existir.
- **Pós-Condição**: A mesa e seus vínculos de participação são excluídos.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1 - Entra na tela de mesas e seleciona a mesa desejada. | 2 - Mostra os detalhes da mesa e a opção "Excluir mesa". |
| 3 - Clica em "Excluir mesa". | 4 - Exibe uma tela pedindo confirmação, informando que a ação é irreversível e removerá todos os participantes vinculados. |
| 5 - Confirma a exclusão. | 6 - Remove a mesa e os dados associados e exibe mensagem de exclusão com sucesso. |

## Fluxo Alternativo I - Cancelar a exclusão
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 5.1 - Clica em "Cancelar" na tela de confirmação. | 6.1 - Cancela a operação e retorna aos detalhes da mesa, sem alterações. |

## Fluxo Alternativo II - Usuário não é o dono da mesa
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.1 - Tenta excluir uma mesa da qual apenas participa. | 4.1 - Exibe mensagem informando que apenas o dono (mestre) da mesa pode excluí-la e não prossegue com a exclusão. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

## Diagrama de Classes de Projeto
