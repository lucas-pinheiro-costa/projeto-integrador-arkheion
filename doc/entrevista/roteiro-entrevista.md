# Roteiro de Entrevista para Elicitação de Requisitos — Arkheion

Elicitação de características do **cenário de jogo de RPG de mesa (Tormenta 20)** para o qual o sistema **Arkheion** se destina — plataforma web de criação e gerenciamento de fichas de personagem e mesas de jogo.

**Membros da equipe:**
1. Agnes Barbosa
2. Nathan Cavalcante
---

## Descrição do projeto

O Arkheion é uma plataforma web para criação e gerenciamento de fichas de personagem do sistema de RPG de mesa Tormenta 20 (edição Jogo do Ano). O objetivo desta entrevista é elicitar as características do cenário atual de jogo — como jogadores e mestres criam, preenchem e usam fichas durante as sessões — a fim de validar e refinar os requisitos do sistema.

---

## Principais stakeholders entrevistados

Este roteiro deve ser aplicado, com as adaptações indicadas, aos **dois principais stakeholders** do cenário:

| Stakeholder | Papel no cenário | Foco da entrevista |
| :--- | :--- | :--- |
| **Jogador** | Controla um personagem, mantém sua própria ficha. | Criação/preenchimento de ficha, consulta de recursos em jogo, cálculos das regras. |
| **Mestre de Jogo (GM)** | Narra a história, administra a mesa e as fichas dos jogadores. | Organização da mesa, acompanhamento e edição das fichas dos jogadores, condução da sessão. |

> As perguntas comuns valem para ambos. As caixas **➤ Adaptação (Jogador)** e **➤ Adaptação (Mestre)** indicam como reformular ou complementar a pergunta para cada perfil.

---

## Perfil do Cliente / Futuro Usuário

Preencher no início de cada entrevista:

- **Nome:** _______________________
- **Empresa / Grupo / Mesa:** _______________________
- **Área de atuação (contexto de jogo):** _______________________ *(ex.: mesa presencial, mesa online via Discord/Meet, loja/clube de RPG)*
- **Cargo / Papel na mesa:** ( ) Jogador  ( ) Mestre  ( ) Ambos
- **Tempo de experiência com RPG / Tormenta 20:** _______________________

---

## Parte 1 — Estabelecer o contexto (Processo/Cenário/Negócio)

**1. Quais são as suas principais responsabilidades durante uma sessão de RPG?**
> ➤ **Adaptação (Jogador):** O que você precisa manter atualizado na sua ficha ao longo da sessão (vida, mana, condições, itens)?
> ➤ **Adaptação (Mestre):** Além de narrar, o que você precisa acompanhar nas fichas dos jogadores durante a sessão?

**2. Qual a descrição geral de como uma ficha de personagem é criada e usada hoje, do início ao fim?**
> ➤ **Adaptação (Jogador):** Descreva o passo a passo desde criar um personagem novo até usá-lo em jogo.
> ➤ **Adaptação (Mestre):** Descreva como você organiza uma mesa nova e reúne/confere as fichas dos jogadores.

**3. Que "saídas" (informações ou artefatos) esse processo produz e para quem?**
> ➤ **Adaptação (Jogador):** Que informações da sua ficha você precisa mostrar ao mestre ou a outros jogadores?
> ➤ **Adaptação (Mestre):** Que informações consolidadas da mesa você usa (nível médio do grupo, recursos disponíveis, NPCs)?

**4. Como o "sucesso" de uma sessão bem organizada é medido hoje? Há algum indicador?**
> *(ex.: sessão sem interrupções para consultar regras, ninguém perdeu a ficha, cálculos corretos)*
> ➤ **Adaptação (Jogador):** Quanto tempo você perde procurando informações ou refazendo contas na ficha?
> ➤ **Adaptação (Mestre):** Com que frequência a sessão trava porque uma ficha está incompleta ou com erro de conta?

**5. Que problemas interferem no bom andamento do processo hoje?**

**6. Que situações tornam a execução das atividades mais fácil ou mais difícil?**
> ➤ **Adaptação (Jogador):** Preencher a ficha em papel x planilha x app — o que ajuda e o que atrapalha?
> ➤ **Adaptação (Mestre):** Mesa presencial x online muda como você acompanha as fichas?

---

## Parte 2 — Avaliação do Problema

**7. Quais problemas você acha que o processo de criar/gerenciar fichas apresenta?**
> **Dica:** continue perguntando *"Algo mais?"* até esgotar a lista.

Para **cada problema listado**, pergunte:
- Por que o problema existe?
- Como o problema é resolvido agora?
- Como você gostaria de resolvê-lo?

> ➤ **Adaptação (Jogador):** Foque em cálculos manuais (perícias, CD de magia, CA), controle de vida/mana e evolução de nível.
> ➤ **Adaptação (Mestre):** Foque em reunir fichas dispersas, conferir consistência com as regras e visualizar/editar fichas dos jogadores.

---

## Parte 3 — Entendendo o ambiente do sistema

**Quem são os participantes do cenário que serão afetados pela implantação do Arkheion?**
> *(jogadores, mestre, eventuais espectadores)*

**Qual a função e as responsabilidades de cada participante?**

**O processo é apoiado hoje por algum software? Se sim, quais limitações ele apresenta?**
> *(ex.: Fichas de Nimb, app Tormenta 20, Roll20, Owlbear Rodeo, Discord, planilhas)*
> ➤ **Adaptação (Jogador):** O que falta nas ferramentas de ficha que você já usou?
> ➤ **Adaptação (Mestre):** As ferramentas atuais te deixam ver e editar a ficha dos jogadores com facilidade?

---

## Parte 4 — Recapitular o entendimento

Liste e leia os problemas descritos, **usando as suas próprias palavras**, e confirme com o entrevistado:

> "Você me disse que ..."

---

## Parte 5 — Suposições do analista sobre os problemas

Validar ou invalidar cada suposição. Para cada problema, pergunte:
- Este é um problema real?
- Quais as razões para a existência deste problema?
- Como você resolve isso atualmente?
- Como você gostaria de resolver?

**Suposições a validar no contexto do Arkheion:**
- Os cálculos manuais (perícias, CD de magias, CA, efeitos de equipamentos) são fonte frequente de erro e lentidão.
- Fichas em papel se perdem ou ficam desatualizadas entre sessões.
- O mestre tem dificuldade de acompanhar as fichas de todos os jogadores em tempo real.
- Novos jogadores desistem por não saber preencher uma ficha física.

---

## Parte 6 — Avaliar a solução proposta

Apresente características candidatas do sistema e colha a opinião:

> "E se o sistema tivesse **[característica]** para resolver **[problema]** que você citou?"
>
> - Como você classificaria esta solução? A solução é adequada?

**Características a testar com o Jogador:**
- Cálculo automático de perícias, habilidades, CD de magias e CA.
- Controle de vida e mana atualizável em tempo real.
- Subida de nível guiada, com distribuição de pontos e desbloqueio de habilidades.

**Características a testar com o Mestre:**
- Criação de mesa com convite/gestão de participantes.
- Visualização e edição das fichas dos jogadores da mesa.
- Acesso centralizado às informações da campanha.

---

## Encerramento

- Há mais alguém que deveríamos entrevistar?
- Podemos entrar em contato para dúvidas ou validação de protótipos?
- Existe algo importante que não perguntamos?
