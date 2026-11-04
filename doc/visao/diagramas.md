# Diagramas do Arkheion

Diagramas em Mermaid do sistema de gerenciamento de fichas de RPG (Tormenta 20).

---

## 1. Diagrama de Contexto (C4 - Nível 1)

Mostra o Arkheion como uma caixa central e seus atores externos.

```mermaid
C4Context
    title Diagrama de Contexto - Arkheion

    Person(jogador, "Jogador", "Cria e gerencia a ficha do próprio personagem e consulta recursos durante a sessão.")
    Person(mestre, "Mestre de Jogo", "Cria e administra mesas; visualiza e edita fichas dos jogadores.")

    System(arkheion, "Arkheion", "Plataforma web para criação e gerenciamento de fichas de personagem e mesas de RPG (Tormenta 20), com cálculos automáticos das regras.")

    System_Ext(navegador, "Navegador Web", "Cliente por onde os usuários acessam a plataforma.")

    Rel(jogador, arkheion, "Cria e edita fichas, controla vida/mana, sobe de nível", "HTTPS")
    Rel(mestre, arkheion, "Cria mesas, gerencia participantes e fichas", "HTTPS")
    Rel(jogador, navegador, "Usa")
    Rel(mestre, navegador, "Usa")
    Rel(navegador, arkheion, "Requisições", "HTTPS")

    UpdateLayoutConfig($c4ShapeInRow="2", $c4BoundaryInRow="1")
```

---

## 2. Diagrama de Fluxo de Dados (DFD)

Fluxo de dados entre usuários, processos internos e depósitos de dados.

```mermaid
flowchart TD
    subgraph externo["Entidades externas"]
        U([Jogador / Mestre])
    end

    subgraph sistema["Arkheion"]
        P1[["1. Autenticar e gerenciar conta"]]
        P2[["2. Gerenciar ficha de personagem"]]
        P3[["3. Calcular atributos (regras T20)"]]
        P4[["4. Gerenciar mesa de jogo"]]
    end

    subgraph dados["Depósitos de dados"]
        D1[("D1 - Usuários")]
        D2[("D2 - Fichas")]
        D3[("D3 - Mesas")]
    end

    U -->|credenciais / dados de cadastro| P1
    P1 -->|dados da conta| D1
    D1 -->|dados da conta| P1
    P1 -->|sessão autenticada| U

    U -->|dados da ficha| P2
    P2 -->|ficha persistida| D2
    D2 -->|ficha| P2
    P2 -->|atributos base| P3
    P3 -->|perícias, CD, CA, habilidades recalculadas| P2
    P2 -->|ficha atualizada| U

    U -->|config. da mesa e participantes| P4
    P4 -->|mesa persistida| D3
    D3 -->|mesa| P4
    P4 -->|fichas da mesa| D2
    P4 -->|visão da mesa| U
```

---

## 3. Diagrama de Atividade (UML) — Criação e edição de ficha

Fluxo de atividades de um jogador criando e editando uma ficha, com o recálculo automático das regras.

```mermaid
flowchart TD
    start([Início]) --> login{Usuário autenticado?}
    login -->|Não| fazerLogin[Autenticar no sistema]
    fazerLogin --> auth{Credenciais válidas?}
    auth -->|Não| erroAuth[Exibir erro de autenticação]
    erroAuth --> fazerLogin
    auth -->|Sim| menu
    login -->|Sim| menu[Acessar área de fichas]

    menu --> criarNova[Criar nova ficha]
    criarNova --> preencher[Preencher atributos base]
    preencher --> salvar

    salvar[Salvar ficha] --> recalc[/Recalcular automaticamente:\nperícias, habilidades, CD de magias e CA/]

    recalc --> editar{Deseja editar\na ficha?}
    editar -->|Sim, atributos/equipamentos| ajustar[Ajustar atributos ou equipamentos]
    ajustar --> recalc
    editar -->|Sim, vida/mana| vidaMana[Atualizar pontos de vida/mana]
    vidaMana --> recalc
    editar -->|Sim, subir de nível| nivel[Incrementar nível e distribuir pontos]
    nivel --> recalc
    editar -->|Não| persistir[Persistir ficha final]

    persistir --> fim([Fim])
```
