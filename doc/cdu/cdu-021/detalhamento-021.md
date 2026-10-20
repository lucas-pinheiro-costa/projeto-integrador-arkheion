# CDU-009. Remover Jogador da Mesa

- **Ator principal**: Mestre (dono da mesa)
- **Atores secundários**: Jogador removido
- **Especificado por**: Nathan Cavalcante
- **Resumo**: O dono da mesa remove um participante da mesa de jogo.
- **Pré-condição**: Estar logado; ser o dono da mesa; existir ao menos um participante além do próprio mestre.
- **Pós-Condição**: O vínculo do participante com a mesa é encerrado (removido ou com data de saída registrada).

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1 - Acessa os detalhes da mesa e visualiza a lista de participantes. | 2 - Exibe os participantes e, ao lado de cada um, a opção "Remover". |
| 3 - Clica em "Remover" no participante desejado. | 4 - Exibe uma confirmação informando qual participante será removido. |
| 5 - Confirma a remoção. | 6 - Encerra o vínculo do participante com a mesa e atualiza a lista exibida. |

## Fluxo Alternativo I - Cancelar a remoção
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 5.1 - Clica em "Cancelar" na confirmação. | 6.1 - Cancela a operação e mantém o participante na mesa. |

## Fluxo Alternativo II - Tentativa de remover o próprio mestre/dono
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.1 - Tenta remover a si mesmo (dono/mestre) da mesa. | 4.1 - Exibe mensagem informando que o dono da mesa não pode ser removido; para sair, deve excluir a mesa (CDU-007). |

## Fluxo Alternativo III - Usuário não é o dono da mesa
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.2 - Participante comum tenta remover outro participante. | 4.2 - Exibe mensagem informando que apenas o dono (mestre) da mesa pode remover participantes. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

## Diagrama de Classes de Projeto
