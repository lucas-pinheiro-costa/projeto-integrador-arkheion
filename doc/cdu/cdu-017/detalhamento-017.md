# CDU-005. Criar Mesa de Jogo

- **Ator principal**: Mestre (usuário que cria e passa a ser dono da mesa)
- **Atores secundários**: ---
- **Especificado por**: Agnes Barbosa
- **Resumo**: O usuário cria uma nova mesa de jogo, definindo nome e descrição, tornando-se o dono/mestre dela.
- **Pré-condição**: Estar logado.
- **Pós-Condição**: A mesa é criada e salva, tendo o usuário atual como dono, e registrado como participante do tipo "Mestre".

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 1 - Entra na tela de mesas. | 2 - Mostra a lista de mesas do usuário e a opção "Criar mesa". |
| 3 - Clica na opção "Criar mesa". | 4 - Exibe o formulário com os campos Nome (obrigatório) e Descrição (opcional). |
| 5 - Preenche o nome, opcionalmente a descrição, e confirma. | 6 - Valida os dados, cria a mesa com o usuário como dono, registra-o como participante do tipo "Mestre" e exibe a mesa criada. |

## Fluxo Alternativo I - Nome não informado
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 5.1 - Confirma sem preencher o campo Nome. | 6.1 - Exibe mensagem de erro informando que o nome da mesa é obrigatório e mantém o formulário preenchido. |

## Fluxo Alternativo II - Usuário não logado
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: |
| 3.1 - Clica na opção "Criar mesa". | 4.1 - Exibe mensagem informando que é necessário estar logado e redireciona para o caso de uso de logar usuário. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

## Diagrama de Classes de Projeto
