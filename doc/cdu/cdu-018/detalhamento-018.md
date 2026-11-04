# CDU-006. Editar Mesa de Jogo

- **Ator principal**: Mestre (dono da mesa)
- **Atores secundários**: ---
- **Especificado por**: Agnes Barbosa
- **Resumo**: O dono da mesa edita as informações da mesa de jogo, como nome e descrição.
- **Pré-condição**: Estar logado; ser o dono da mesa; a mesa já existir.
- **Pós-Condição**: As informações da mesa são atualizadas.

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1 - Entra na tela de mesas e seleciona a mesa desejada. | 2 - Mostra os detalhes da mesa e a opção "Editar mesa". |
| 3 - Clica em "Editar mesa". | 4 - Exibe o formulário preenchido com o nome e a descrição atuais. |
| 5 - Altera os campos desejados e confirma. | 6 - Valida os dados, salva as alterações e exibe a mesa atualizada com mensagem de sucesso. |

## Fluxo Alternativo I - Nome apagado
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 5.1 - Apaga o campo Nome e confirma. | 6.1 - Exibe mensagem de erro informando que o nome da mesa é obrigatório e mantém o formulário em edição. |

## Fluxo Alternativo II - Usuário não é o dono da mesa
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.1 - Tenta acessar a edição de uma mesa da qual participa, mas não é dono. | 4.1 - Exibe mensagem informando que apenas o dono (mestre) da mesa pode editá-la e não apresenta o formulário de edição. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

## Diagrama de Classes de Projeto
