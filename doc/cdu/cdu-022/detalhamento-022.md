# CDU-023. Gerenciar Itens de Personagem

- **Ator principal**: Usuário (jogador dono da ficha)
- **Atores secundários**: ---
- **Especificado por**: Nathan Cavalcante
- **Resumo**: O usuário gerencia o inventário da ficha de personagem, adicionando itens, alterando a quantidade, marcando itens como equipados e removendo itens.
- **Pré-condição**: Estar logado; ter uma ficha de personagem criada.
- **Pós-Condição**: O inventário da ficha é atualizado, refletindo nos cálculos de peso/carga do personagem.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1 - Acessa a ficha e abre a seção "Inventário". | 2 - Exibe os itens do inventário com quantidade, indicação de equipado e o peso/valor total. |
| 3 - Seleciona "Adicionar item". | 4 - Exibe a busca de itens disponíveis (armas, armaduras, poções, kits, etc.). |
| 5 - Escolhe o item, informa a quantidade e confirma. | 6 - Adiciona o item ao inventário, recalcula o peso/valor total e atualiza a exibição. |

## Fluxo Alternativo I - Alterar quantidade de um item existente
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.1 - Altera a quantidade de um item já presente no inventário. | 4.1 - Atualiza a quantidade, recalcula o peso/valor total e atualiza a exibição. |

## Fluxo Alternativo II - Equipar/desequipar item
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.2 - Marca ou desmarca um item como "Equipado". | 4.2 - Atualiza o estado do item e aplica os efeitos correspondentes na ficha (ex.: armadura altera a CA). |

## Fluxo Alternativo III - Remover item
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.3 - Seleciona "Remover" em um item do inventário. | 4.3 - Solicita confirmação; ao confirmar, remove o item e recalcula o peso/valor total. |

## Fluxo Alternativo IV - Item já presente no inventário
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 5.1 - Adiciona um item que já consta no inventário. | 6.1 - Em vez de duplicar, soma à quantidade existente do item e recalcula os totais. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

## Diagrama de Classes de Projeto
