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
| 3 - Preenche os dados nos campos informados. | 4 - Autentica os dados e carrega a tela principal. |

## Fluxo Alternativo I - Senha inválida.
| Ações do ator | Ações do sistema |
| :-----------------: |:-----------------: |   
| 3.1 - Preenche os dados nos campos informados incorretamente, com caracteres inválidos ou acima do limite permitido. | 4.1 - Envia um aviso de senha inválida, pedindo para que tente novamente. A ação se repete até que os dados sejam inseridos corretamente. |
| 5.1 - Insere os dados corretamente. | 6.1 - Autentica os dados e carrega a tela principal. |

## Diagrama de Interação (Comunicação)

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

## Diagrama de Interação (Comunicação)

```mermaid
sequenceDiagram
    actor Usuário
    participant RegisterView
    participant CustomUserCreationForm
    participant User
    participant SistemaAutenticação

    Usuário ->> RegisterView: Acessa a página de registro (GET /register/)
    RegisterView ->> Usuário: Exibe o formulário de registro (register.html)
    Usuário ->> RegisterView: Preenche e envia o formulário (POST /register/)
    RegisterView ->> CustomUserCreationForm: form.is_valid()
    CustomUserCreationForm ->> User: form.save()
    User ->> CustomUserCreationForm: Retorna o usuário criado
    CustomUserCreationForm ->> RegisterView: Dados válidos
    RegisterView ->> SistemaAutenticação: authenticate(request, username, password)
    SistemaAutenticação ->> RegisterView: Retorna o usuário autenticado
    RegisterView ->> SistemaAutenticação: login(request, user)
    SistemaAutenticação ->> RegisterView: Sessão iniciada
    RegisterView ->> Usuário: redirect('home')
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
