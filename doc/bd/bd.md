# Modelo de Dados

## Diagrama ER

```mermaid
erDiagram
    Ficha {
        int id
        int nivel
        string nome
        string divindade
        string cd
        string ca
        int vida_atual
        int mana_atual
        int exp
        string deslocamento
        string tamanho
    }

    Usuario {
        int id
        string nome
    }
    Usuario ||--o{ Ficha : "Possui"

    Atributo {
        int id
        string nome
        int ordem
    }

    AtributoFicha {
        int id
        int valor
    }
    Atributo ||--|{ AtributoFicha : "Compõe"
    Ficha ||--|{ AtributoFicha : "Possui"

    Pericia {
        int id
        string nome
        bool requer_treino
    }

    PericiaTreinada {
        int id
        bool treinado
        int bonus_adicional
    }
    Pericia ||--|{ PericiaTreinada : "Compõe"
    Ficha ||--|{ PericiaTreinada : "Possui"

    AtributoFicha ||--|{ PericiaTreinada : "atributo_chave"

    Ataque {
        int id
        string nome
        string descricao
        string dano
        string tipo_dano
        string resistencia
    }
    Pericia ||--o{ Ataque : "Compõe"
    Ataque }|--|{ Ficha: "Possui"

    Classe {
        int id
        string nome
        string descricao
        string proficiencia
        int vida_base
        int vida_por_nivel
        int mana_base
        int mana_por_nivel
        string pericias_treinadas
        string pericias_para_escolher
    }

    NivelClasseFicha {
        int id
        int nivel
    }
    Classe ||--o{ NivelClasseFicha : "Compõe"
    Ficha ||--o{ NivelClasseFicha : "Possui"
    

    Origem {
        int id
        string nome
        string descricao
        string poderes_concedidos_origem
    }
    Ficha ||--|{ Origem : "Possui"

    Raca {
        int id
        string nome
        string descricao
        string poderes_concedidos_raca
    }
    Ficha ||--|{ Raca : "Possui"

    Habilidade {
        int id
        string nome
        string descricao
        string origem
        bool ativo
        int nivel_habilidade
    }
    Raca ||--o{ Habilidade : "Concede"
    Origem ||--o{ Habilidade : "Concede"
    Classe ||--o{ Habilidade : "Concede"
    Ficha ||--|{ Habilidade : "Possui"
```

- ||--o{ → Relacionamento um para muitos (1:N)
- }o--|| → Relacionamento muitos para um (N:1)
- }|..|{  → Relacionamento muitos para muitos (N:N)

## Modelo Relacional

![Diagrama Entidade-Relacionamento](ER.png)

```mermaid
erDiagram
    USUARIO {
        int id PK
        string nome
        string email
        string senha
    }

    FICHA {
        int id PK
        int dono_id FK
        string nome
        int nivel
        string divindade
        string cd
        string ca
        int vida_atual
        int mana_atual
        int exp
        string deslocamento
        string tamanho
    }

    RACA {
        int id PK
        string nome
        string descricao
        string poderes_concedidos_raca
    }

    ORIGEM {
        int id PK
        string nome
        string descricao
        string poderes_concedidos_origem
    }

    CLASSE {
        int id PK
        string nome
        string descricao
        string proficiencia
        int vida_base
        int vida_por_nivel
        int mana_base
        int mana_por_nivel
        string pericias_treinadas
        string pericias_para_escolher
    }

    HABILIDADE {
        int id PK
        string nome
        string descricao
        string origem
        boolean ativo
        int nivel_habilidade
        int raca_pers_id FK
        int origem_pers_id FK
        int classe_pers_id FK
    }

    ATAQUE {
        int id PK
        string nome
        string descricao
        string dano
        string tipo_dano
        string resistencia
        int pericia_id FK
    }

    PERICIA {
        int id PK
        string nome
        boolean requer_treino
    }

    ATRIBUTO {
        int id PK
        string nome
        int ordem
    }

    ATRIBUTO_FICHA {
        int id PK
        int ficha_id FK
        int atributo_id FK
        int valor
    }

    PERICIA_TREINADA {
        int id PK
        int ficha_id FK
        int pericia_id FK
        boolean treinado
        int bonus_adicional
    }

    NIVEL_CLASSE_FICHA {
        int id PK
        int ficha_id FK
        int classe_id FK
        int nivel
    }

    USUARIO ||--o{ FICHA : ""
    FICHA ||--o{ ATRIBUTO_FICHA : ""
    FICHA ||--o{ PERICIA_TREINADA : ""
    FICHA ||--o{ NIVEL_CLASSE_FICHA : ""
    FICHA ||--o{ RACA : ""
    FICHA ||--o{ ORIGEM : ""
    FICHA ||--o{ HABILIDADE : ""
    FICHA ||--o{ ATAQUE : ""
    PERICIA_TREINADA }|--|| PERICIA : ""
    PERICIA_TREINADA }o--o{ ATRIBUTO_FICHA : ""
    ATRIBUTO_FICHA }|--|| ATRIBUTO : ""
    NIVEL_CLASSE_FICHA }|--|| CLASSE : ""
    HABILIDADE }|--|| RACA : ""
    HABILIDADE }|--|| ORIGEM : ""
    HABILIDADE }|--|| CLASSE : ""
    ATAQUE }|--|| PERICIA : ""
```

- ||--o{ → Relacionamento um para muitos (1:N)
- }o--|| → Relacionamento muitos para um (N:1)
- }|..|{  → Relacionamento muitos para muitos (N:N)

## Dicionário de Dados

### **Tabela**: USUARIO

*Descrição*: Armazena os dados dos usuários do sistema.  
*Observações*: Cada usuário pode possuir várias fichas.

| Colunas | Descrição                | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ------- | ------------------------ | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id      | Identificador único      | int          | -       | ❌   | ✔️  | ❌  | ✔️     | ✔️       | -       | -     |
| nome    | Nome do usuário          | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| email   | E-mail do usuário        | string       | -       | ❌   | ❌  | ❌  | ✔️     | ❌       | -       | -     |
| senha   | Senha do usuário         | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |

---

### **Tabela**: FICHA

*Descrição*: Armazena os dados das fichas dos personagens.  
*Observações*: Cada ficha pertence a um usuário e pode ter múltiplos relacionamentos com outras tabelas.

| Colunas       | Descrição                          | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default                  | Check |
| ------------- | ---------------------------------- | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------------------------ | ----- |
| id            | Identificador único                | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️       | -                        | -     |
| nome          | Nome da ficha                      | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | -                        | -     |
| nivel         | Nível do personagem                | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 0                        | -     |
| divindade     | Divindade escolhida                | string       | 2       | ❌   | ❌  | ❌  | ❌     | ❌       | 'NO'                     | -     |
| cd            | Classe de dificuldade de magias    | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | '10'                     | -     |
| ca            | Classe de armadura                 | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | '10'                     | -     |
| vida_atual    | Vida atual do personagem           | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 0                        | -     |
| mana_atual    | Mana atual do personagem           | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 0                        | -     |
| exp           | Experiência acumulada              | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 0                        | -     |
| deslocamento  | Deslocamento do personagem         | string       | 50      | ❌   | ❌  | ❌  | ❌     | ❌       | '9 metros/ 6 quadrados'  | -     |
| tamanho       | Tamanho do personagem              | string       | 50      | ❌   | ❌  | ❌  | ❌     | ❌       | 'Médio'                  | -     |
| dono_id       | Referência ao usuário dono da ficha| int          | -       | ❌   | ❌  | ✔️  | ❌     | ❌       | -                        | -     |

---

### **Tabela**: PERICIA

*Descrição*: Armazena as perícias disponíveis no sistema.  
*Observações*: Cada perícia pode estar associada a múltiplas fichas através da tabela PERICIA_TREINADA.

| Colunas         | Descrição                | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| --------------- | ------------------------ | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id              | Identificador único      | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️       | -       | -     |
| nome            | Nome da perícia          | string       | 3       | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| requer_treino   | Indica se requer treino  | bool         | -       | ❌   | ❌  | ❌  | ❌     | ❌       | False   | -     |

---

### **Tabela**: ATRIBUTO

*Descrição*: Armazena os atributos disponíveis no sistema.  
*Observações*: Cada atributo pode estar associado a múltiplas fichas através da tabela ATRIBUTO_FICHA.

| Colunas | Descrição                | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ------- | ------------------------ | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id      | Identificador único      | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️       | -       | -     |
| nome    | Nome do atributo         | string       | 3       | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| ordem   | Ordem de exibição        | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 1       | -     |

---

### **Tabela**: PERICIA_TREINADA

*Descrição*: Armazena as perícias treinadas associadas a uma ficha.  
*Observações*: Relaciona fichas, perícias e atributos.

| Colunas           | Descrição                          | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ----------------- | ---------------------------------- | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id                | Identificador único                | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️     | -       | -     |
| ficha_id          | Referência à ficha                 | int          | -       | ❌   | ❌  | ✔️  | ❌     | ❌     | -       | -     |
| pericia_id        | Referência à perícia               | int          | -       | ❌   | ❌  | ✔️  | ❌     | ❌     | -       | -     |
| atributo_ficha_id | Referência à perícia               | int          | -       | ❌   | ❌  | ✔️  | ❌     | ❌     | -       | -     |
| treinado          | Indica se a perícia está treinada  | bool         | -       | ❌   | ❌  | ❌  | ❌     | ❌     | False   | -     |
| bonus_adicional   | Bônus adicional na perícia         | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌     | 0       | -     |

---

### **Tabela**: ATRIBUTO_FICHA

*Descrição*: Armazena os valores dos atributos associados a uma ficha.  
*Observações*: Relaciona fichas e atributos.

| Colunas     | Descrição                | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ----------- | ------------------------ | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id          | Identificador único      | int          | -       | ❌  | ✔️  | ❌  | ❌     | ✔️      | -       | -     |
| atributo_id | Referência ao atributo   | int          | -       | ❌  | ❌  | ✔️  | ❌     | ❌      | -       | -     |
| ficha_id    | Referência à ficha       | int          | -       | ❌  | ❌  | ✔️  | ❌     | ❌      | -       | -     |
| valor       | Valor do atributo        | int          | -       | ❌  | ❌  | ❌  | ❌     | ❌      | -       | -     |

---

### **Tabela**: ATAQUE

*Descrição*: Armazena os ataques associados a uma ficha.  
*Observações*: Cada ataque pode estar associado a uma perícia.

| Colunas       | Descrição                           | Tipo de Dado | Tamanho | Null | PK   | FK   | Unique | Identity| Default | Check |
| ------------- | ----------------------------------- | ------------ | ------- | ---- | ---  | ---  | ------ | --------| ------- | ----- |
| id            | Identificador único                 | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️     | -       | -     |
| nome          | Nome do ataque                      | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌     | -       | -     |
| descricao     | Descrição do ataque                 | string       | -       | ❌   | ❌  | ❌  | ❌     | ❌     | -       | -     |
| dano          | Dano causado pelo ataque            | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌     | -       | -     |
| tipo_dano     | Tipo de dano do ataque              | string       | 3       | ❌   | ❌  | ❌  | ❌     | ❌     | -       | -     |
| resistencia   | Resistência ao ataque               | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌     | '---'   | -     |
| pericia_id    | Referência à perícia usada no ataque| int          | -       | ✔️   | ❌  | ✔️  | ❌     | ❌     | -       | -     |

---

### **Tabela**: CLASSE

*Descrição*: Armazena as classes disponíveis no sistema.  
*Observações*: Cada classe pode estar associada a múltiplas fichas através da tabela NIVEL_CLASSE_FICHA.

| Colunas               | Descrição                          | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| --------------------- | ---------------------------------- | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id                    | Identificador único                | int          | -       | ❌   | ✔️ | ❌  | ❌    | ✔️       | -       | -     |
| nome                  | Nome da classe                     | string       | 200     | ❌   | ❌ | ❌  | ❌    | ❌       | -       | -     |
| descricao             | Descrição da classe                | string       | -       | ✔️   | ❌ | ❌  | ❌    | ❌       | -       | -     |
| proficiencia          | Proficiências da classe            | string       | -       | ❌   | ❌ | ❌  | ❌    | ❌       | -       | -     |
| vida_base             | Vida base da classe                | int          | -       | ❌   | ❌ | ❌  | ❌    | ❌       | 0       | -     |
| vida_por_nivel        | Vida por nível da classe           | int          | -       | ❌   | ❌ | ❌  | ❌    | ❌       | 0       | -     |
| mana_base             | Mana base da classe                | int          | -       | ❌   | ❌ | ❌  | ❌    | ❌       | 0       | -     |
| mana_por_nivel        | Mana por nível da classe           | int          | -       | ❌   | ❌ | ❌  | ❌    | ❌       | 0       | -     |
| pericias_treinadas    | Perícias treinadas da classe       | string       | -       | ✔️   | ❌ | ❌  | ❌    | ❌       | -       | -     |
| pericias_para_escolher| Perícias para escolher da classe   | string       | -       | ✔️   | ❌ | ❌  | ❌    | ❌       | -       | -     |

---

### **Tabela**: NIVEL_CLASSE_FICHA

*Descrição*: Armazena os níveis de classe associados a uma ficha.  
*Observações*: Relaciona fichas e classes.

| Colunas     | Descrição                | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ----------- | ------------------------ | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id          | Identificador único      | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️       | -       | -     |
| classe_id   | Referência à classe      | int          | -       | ❌   | ❌  | ✔️  | ❌     | ❌       | -       | -     |
| ficha_id    | Referência à ficha       | int          | -       | ❌   | ❌  | ✔️  | ❌     | ❌       | -       | -     |
| nivel       | Nível da classe na ficha | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 1       | -     |

---

### **Tabela**: ORIGEM

*Descrição*: Armazena as origens disponíveis no sistema.  
*Observações*: Cada origem pode estar associada a múltiplas fichas.

| Colunas                   | Descrição                          | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ------------------------- | ---------------------------------- | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id                        | Identificador único                | int          | -       | ❌   | ✔️ | ❌  | ❌    | ✔️       | -       | -     |
| nome                      | Nome da origem                     | string       | 200     | ❌   | ❌ | ❌  | ❌    | ❌       | -       | -     |
| descricao                 | Descrição da origem                | string       | -       | ✔️   | ❌ | ❌  | ❌    | ❌       | -       | -     |
| poderes_concedidos_origem | Poderes concedidos pela origem     | string       | 200     | ✔️   | ❌ | ❌  | ❌    | ❌       | -       | -     |

---

### **Tabela**: RACA

*Descrição*: Armazena as raças disponíveis no sistema.  
*Observações*: Cada raça pode estar associada a múltiplas fichas.

| Colunas                | Descrição                          | Tipo de Dado | Tamanho | Null | PK  | FK  | Unique | Identity | Default | Check |
| ---------------------- | ---------------------------------- | ------------ | ------- | ---- | --- | --- | ------ | -------- | ------- | ----- |
| id                     | Identificador único                | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️       | -       | -     |
| nome                   | Nome da raça                       | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| descricao              | Descrição da raça                  | string       | -       | ✔️   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| poderes_concedidos_raca| Poderes concedidos pela raça       | string       | 200     | ✔️   | ❌  | ❌  | ❌     | ❌       | -       | -     |

---

### **Tabela**: HABILIDADE

*Descrição*: Armazena as habilidades disponíveis no sistema.  
*Observações*: Cada habilidade pode estar associada a raças, origens ou classes, ou pode não ser associada a nenhuma.

| Colunas           | Descrição                          | Tipo de Dado | Tamanho | Null | PK   | FK  | Unique  | Identity | Default | Check |
| ----------------- | ---------------------------------- | ------------ | ------- | ---- | ---- | --- | ------- | -------- | ------- | ----- |
| id                | Identificador único                | int          | -       | ❌   | ✔️  | ❌  | ❌     | ✔️       | -       | -     |
| nome              | Nome da habilidade                 | string       | 200     | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| descricao         | Descrição da habilidade            | string       | -       | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| origem            | Origem da habilidade               | string       | 2       | ❌   | ❌  | ❌  | ❌     | ❌       | -       | -     |
| ativo             | Indica se a habilidade está ativa  | bool         | -       | ❌   | ❌  | ❌  | ❌     | ❌       | False   | -     |
| nivel_habilidade  | Nível da habilidade                | int          | -       | ❌   | ❌  | ❌  | ❌     | ❌       | 0       | -     |
| raca_id           | Referência à raça                  | int          | -       | ✔️   | ❌  | ✔️  | ❌     | ❌       | -       | -     |
| origem_id         | Referência à origem                | int          | -       | ✔️   | ❌  | ✔️  | ❌     | ❌       | -       | -     |
| classe_id         | Referência à classe                | int          | -       | ✔️   | ❌  | ✔️  | ❌     | ❌       | -       | -     |
