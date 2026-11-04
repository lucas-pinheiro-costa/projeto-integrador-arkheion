# Histórias de Usuário — Arkheion

Quatro requisitos do projeto reescritos no formato de **História de Usuário (HU)** visto em sala:

> **Como** [persona], **quero** [ação], **para** [benefício].

Cada história traz pelo menos dois **critérios de aceitação** no formato **Dado / Quando / Então** (BDD), incluindo casos de erro/bloqueio, conforme recomendado no material.

> Personas específicas (evitando "Como usuário..."): **Jogador** e **Mestre**. As ações descrevem a *necessidade*, não a solução técnica.

---

## HU-01 — Acessar a conta
*(Requisito F01 — Autenticação · Especificado por: Agnes Barbosa)*

### Requisito original
> O usuário autentica-se no sistema.

### História de usuário
> **Como** jogador,
> **quero** entrar na minha conta com e-mail e senha,
> **para** acessar as fichas e mesas que já salvei.

### Critérios de aceitação
1. **Dado** que o jogador está na tela de login e possui uma conta,
   **quando** informa e-mail e senha corretos e confirma,
   **então** o sistema o autentica e exibe a área com suas fichas e mesas.
2. **Dado** que o jogador está na tela de login,
   **quando** informa e-mail ou senha incorretos,
   **então** o sistema bloqueia o acesso e exibe uma mensagem informando que as credenciais são inválidas.
3. **Dado** que o jogador não está autenticado,
   **quando** tenta acessar diretamente a página de uma ficha,
   **então** o sistema o redireciona para a tela de login.

---

## HU-02 — Criar a ficha do personagem
*(Requisito F03 — Gerenciamento de ficha · Especificado por: Agnes Barbosa)*

### Requisito original
> O usuário cria uma nova ficha de personagem contendo seus atributos.

### História de usuário
> **Como** jogador,
> **quero** criar a ficha do meu personagem escolhendo raça, classe, origem e atributos,
> **para** começar a jogar sem precisar calcular manualmente perícias, vida e mana.

### Critérios de aceitação
1. **Dado** que o jogador está autenticado e na tela de criação de ficha,
   **quando** informa o nome e os atributos e escolhe raça, classe e origem,
   **então** o sistema cria a ficha e exibe perícias, vida e mana já calculadas automaticamente.
2. **Dado** que o jogador está preenchendo a ficha,
   **quando** confirma sem informar o nome do personagem,
   **então** o sistema não cria a ficha e indica que o nome é obrigatório.
3. **Dado** que o jogador informou um nível fora do intervalo permitido (1 a 20),
   **quando** tenta salvar a ficha,
   **então** o sistema exibe uma mensagem pedindo um nível válido e não salva.

---

## HU-03 — Controlar vida e mana durante a sessão
*(Requisito F07 — Controle de Mana e Vida · Especificado por: Nathan Cavalcante)*

### Requisito original
> O usuário poderá atualizar valores de pontos de mana e vida conforme uso ou restauração.

### História de usuário
> **Como** jogador,
> **quero** atualizar meus pontos de vida e mana durante o combate,
> **para** acompanhar meus recursos em tempo real sem perder o ritmo da partida.

### Critérios de aceitação
1. **Dado** que o jogador está com a ficha aberta em uma sessão,
   **quando** reduz os pontos de vida ao sofrer dano,
   **então** o sistema registra o novo valor e o exibe imediatamente na ficha.
2. **Dado** que o jogador recupera vida ou mana (descanso, poção, magia),
   **quando** aumenta o valor,
   **então** o sistema atualiza o total, **sem** ultrapassar o máximo da ficha.
3. **Dado** que o jogador tenta informar um valor de vida ou mana negativo ou não numérico,
   **quando** confirma a alteração,
   **então** o sistema rejeita a entrada e mantém o último valor válido.

---

## HU-04 — Convidar jogadores para a mesa
*(Requisito F04 — Gerenciamento de mesa / CDU-008 · Especificado por: Nathan Cavalcante)*

### Requisito original
> O sistema deve permitir que o usuário crie uma mesa de jogo definindo nome, participantes e configurações iniciais.

### História de usuário
> **Como** mestre,
> **quero** convidar jogadores para a minha mesa,
> **para** reunir o grupo e acompanhar as fichas de todos em um só lugar.

### Critérios de aceitação
1. **Dado** que o mestre é o dono de uma mesa já criada,
   **quando** busca um usuário pelo nome/e-mail e confirma o convite,
   **então** o sistema adiciona esse usuário como participante da mesa.
2. **Dado** que o mestre informou um usuário que não existe,
   **quando** confirma o convite,
   **então** o sistema informa que nenhum usuário foi encontrado e não adiciona ninguém.
3. **Dado** que um participante comum (não dono) está na mesa,
   **quando** tenta convidar outro jogador,
   **então** o sistema bloqueia a ação e informa que apenas o mestre da mesa pode convidar.
