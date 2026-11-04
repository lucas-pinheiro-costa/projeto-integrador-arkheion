# CDU-008. Convidar Jogador para Mesa

- **Ator principal**: Mestre (dono da mesa)
- **Atores secundários**: Jogador convidado
- **Especificado por**: Nathan Cavalcante
- **Resumo**: O dono da mesa convida um usuário para participar da mesa, definindo seu tipo de participação (Jogador ou Observador).
- **Pré-condição**: Estar logado; ser o dono da mesa; a mesa já existir.
- **Pós-Condição**: O usuário é adicionado como participante da mesa com o tipo escolhido.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1 - Acessa os detalhes da mesa e seleciona "Convidar jogador". | 2 - Exibe o campo de busca de usuário e a opção de tipo de participação (Jogador/Observador). |
| 3 - Informa o nome de usuário/e-mail e seleciona o tipo de participação. | 4 - Busca o usuário e exibe o resultado correspondente. |
| 5 - Confirma o convite. | 6 - Adiciona o usuário como participante da mesa com o tipo escolhido e exibe mensagem de sucesso. |

## Fluxo Alternativo I - Usuário não encontrado
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.1 - Informa um usuário inexistente. | 4.1 - Exibe mensagem informando que nenhum usuário foi encontrado e permite nova busca. |

## Fluxo Alternativo II - Usuário já participa da mesa
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 5.1 - Confirma o convite de um usuário que já é participante. | 6.1 - Exibe mensagem informando que o usuário já faz parte da mesa e não cria duplicata. |

## Fluxo Alternativo III - Usuário não é o dono da mesa
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1.1 - Participante comum tenta acessar "Convidar jogador". | 2.1 - Exibe mensagem informando que apenas o dono (mestre) da mesa pode convidar jogadores. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

## Diagrama de Classes de Projeto
