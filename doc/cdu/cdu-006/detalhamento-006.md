# CDU006. Logar usuário.

- **Ator principal**: Jogador
- **Atores secundários**: ---
- **Resumo**: O usuário loga em sua conta.
- **Pré-condição**: Ter uma conta.
- **Pós-Condição**: ---

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela principal e selecionar logar. | 1 - Mostra a tela de Login. |  
| 2 - Preenche os dados nos campos informados. | 2 - Autentica os dados e carrega a tela de perfil do usuário. |

## Fluxo Alternativo I - Senha incorreta.
| Ações do ator | Ações do sistema |
| :-----------------: |:-----------------: | 
| 1.1 - Entra na tela principal e selecionar logar. | 1.1 - Mostra a tela de Login. |  
| 1.2 - Preenche os dados nos campos informados incorretamente. | 1.2 - Envia um aviso de senha incorreta, pedindo para que tente novamente. A ação se repete até que os dados sejam inseridos corretamente. |
| 1.3 - Insere os dados corretamente. | 1.3 - Autentica os dados e carrega a tela de perfil do usuário. |

## Fluxo Alternativo II - Conta não encontrada/ Usuário inválido.
| Ações do ator | Ações do sistema |
| :-----------------: |:-----------------: | 
| 1.1 - Entra na tela principal e selecionar logar. | 1.1 - Mostra a tela de Login. |  
| 1.2 - Preenche os dados nos campos informados incorretamente. | 1.2 - Envia um aviso constando um usuário não cadastrado, pedindo para que tente novamente ou que faça uma nova conta. A ação se repete até que os dados sejam inseridos corretamente ou que seja direcionado ao caso de uso de criação de conta. |
| 1.3 - Insere os dados corretamente. | 1.3 - Autentica os dados e carrega a tela de perfil do usuário. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...