# CDU007. Criar conta.

- **Ator principal**: Usuário
- **Atores secundários**: ---
- **Resumo**: O usuário cria uma conta.
- **Pré-condição**: ---
- **Pós-Condição**: ---

## Fluxo Principal
| Ações do ator | Ações do sistema |
| :-----------------: | :-----------------: | 
| 1 - Entra na tela principal e selecionar "Registre-se". | 2 - Exibe o formulário de criação de conta. |  
| 3 - Preenche os dados nos campos informados. | 4 - Autentica os dados e carrega a tela de perfil do usuário. |

## Fluxo Alternativo I - Senha inválida.
| Ações do ator | Ações do sistema |
| :-----------------: |:-----------------: |   
| 3.1 - Preenche os dados nos campos informados incorretamente, com caracteres inválidos ou acima do limite permitido. | 4.1 - Envia um aviso de senha inválida, pedindo para que tente novamente. A ação se repete até que os dados sejam inseridos corretamente. |
| 5.1 - Insere os dados corretamente. | 6.1 - Autentica os dados e carrega a tela de perfil do usuário. |

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

```mermaid
sequenceDiagram
    participant Usuário
    participant RegisterView
    participant CustomUserCreationForm
    participant User
    participant SistemaAutenticação

    Usuário ->> RegisterView: Acessa a página de registro
    RegisterView ->> Usuário: Exibe o formulário de registro (register.html)
    Usuário ->> RegisterView: Preenche e envia o formulário
    RegisterView ->> CustomUserCreationForm: Valida os dados
    CustomUserCreationForm ->> User: Cria uma nova instância de User
    User ->> CustomUserCreationForm: Retorna o usuário criado
    CustomUserCreationForm ->> RegisterView: Dados válidos
    RegisterView ->> SistemaAutenticação: Autentica o usuário automaticamente
    SistemaAutenticação ->> RegisterView: Sessão iniciada
    RegisterView ->> Usuário: Redireciona para a página inicial
```

## Diagrama de Classes de Projeto

```mermaid
classDiagram
    class User {
        +username: String
        +email: String
        +password: String
        +create_user(): User
        +set_password(): void
    }

    class CustomUserCreationForm {
        +username: String
        +email: String
        +password1: String
        +password2: String
        +save(): User
    }

    class RegisterView {
        +get(): HttpResponse
        +post(): HttpResponse
    }

    class register.html {
        +render_form(): HTML
    }

    User <|-- CustomUserCreationForm : usa
    CustomUserCreationForm <|-- RegisterView : usa
    RegisterView --> register.html : renderiza
```

> Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).

## Diagrama de Interação (Sequência ou Comunicação)

> Substituir pela imagem correspondente...

## Diagrama de Classes de Projeto

> Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...