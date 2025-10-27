# Caso de Teste - CDU007. Criar conta

- **Resumo**: O usuário cria uma conta no sistema para poder acessar as funcionalidades do Arkheion.

## Histórico da Alteração

|    Data    | Versão | Descrição                    | Autor(es)          |
| :--------: | ------ | ---------------------------- | ------------------ |
| 02/10/2025 | 1.0    | Versão inicial do documento. | Nathan Cavalcante. |

## Testes Funcionais

### Fluxo Principal

| Nome de Usuário   | Email               | Senha         | Confirmação Senha | Resultado Esperado                         | Resultado Obtido | Situação |
| ----------------- | ------------------- | ------------- | ----------------- | ------------------------------------------ | ---------------- | -------- |
| usuario_teste     | usuario@teste.com   | MinhaSenh@123 | MinhaSenh@123     | Conta criada com sucesso                   |                  |          |
| novo_usuario      | novo@email.com      | Senha@456     | Senha@456         | Conta criada via fluxo alternativo         |                  |          |
| (vazio)           | teste@email.com     | Senha@789     | Senha@789         | Erro: "Este campo é obrigatório"           |                  |          |
| usuario_valido    | (vazio)             | Senha@789     | Senha@789         | Erro: "Este campo é obrigatório"           |                  |          |
| usuario_teste     | email_invalido      | Senha@789     | Senha@789         | Erro: "Insira um endereço de email válido" |                  |          |
| usuario_teste     | teste@email.com     | 123           | 123               | Aviso de senha inválida                    |                  |          |
| usuario_teste     | teste@email.com     | MinhaSenh@123 | SenhasDiferentes  | Erro: "As senhas não coincidem"            |                  |          |
| usuario_existente | novo@email.com      | Senha@789     | Senha@789         | Erro: "Um usuário com esse nome já existe" |                  |          |
| novo_usuario      | email@existente.com | Senha@789     | Senha@789         | Erro: "Este email já está em uso"          |                  |          |
| usuário@inválido  | teste@email.com     | Senha@789     | Senha@789         | Erro de validação de caracteres            |                  |          |
| usuario_teste     | teste@email.com     | MinhaSenh@123 | MinhaSenh@123     | Conta criada após correção                 |                  |          |
