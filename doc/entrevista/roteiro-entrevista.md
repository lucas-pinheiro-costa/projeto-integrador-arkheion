# Roteiro de Entrevista para Elicitação de Requisitos — Arkheion

Elicitação de características do **cenário de jogo de RPG de mesa (Tormenta 20)** para o qual o sistema **Arkheion** se destina — plataforma web de criação e gerenciamento de fichas de personagem e mesas de jogo.

**Membros da equipe:**
1. Agnes Barbosa
2. Nathan Cavalcante

---

## Orientações ao entrevistador

> Leia antes de aplicar o roteiro.

- Prefira **perguntas abertas**; use as perguntas fechadas apenas para confirmar.
- **Não induza a resposta.** Pergunte primeiro de forma neutra ("Como é hoje?") e só depois aprofunde ("Isso te toma tempo?").
- Depois de cada resposta, aprofunde com *"Por quê?"*, *"Pode dar um exemplo?"*, *"Algo mais?"*.
- Deixe o entrevistado falar; registre com as palavras dele (grave, com autorização, ou anote).
- Não prometa funcionalidades; o objetivo é **entender o cenário atual**, não vender a solução.
- Uma pergunta de cada vez — evite perguntas "duplas".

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
> Sempre que o entrevistado for **iniciante** (ou lembrar de quando começou), use a caixa **➤ Foco (Iniciante)** — a dificuldade de novos jogadores é o problema central que o Arkheion busca resolver.

---

## Perfil do Cliente / Futuro Usuário

Preencher no início de cada entrevista:

- **Nome:** _______________________
- **Empresa / Grupo / Mesa:** _______________________
- **Área de atuação (contexto de jogo):** _______________________ *(ex.: mesa presencial, mesa online via Discord/Meet, loja/clube de RPG)*
- **Cargo / Papel na mesa:** ( ) Jogador  ( ) Mestre  ( ) Ambos
- **Tempo de experiência com RPG / Tormenta 20:** _______________________
- **Com que frequência joga:** ( ) Semanal  ( ) Quinzenal  ( ) Mensal  ( ) Esporádico
- **Dispositivo que usa na mesa:** ( ) Celular  ( ) Tablet  ( ) Notebook/PC  ( ) Papel  ( ) Outro: ____

---

## Parte 1 — Estabelecer o contexto (Processo/Cenário/Negócio)

**1. Quais são as suas principais responsabilidades durante uma sessão de RPG?**
> ➤ **Adaptação (Jogador):** O que você precisa manter atualizado na sua ficha ao longo da sessão (vida, mana, condições, itens)?
> ➤ **Adaptação (Mestre):** Além de narrar, o que você precisa acompanhar nas fichas dos jogadores durante a sessão?

**2. Qual a descrição geral de como uma ficha de personagem é criada e usada hoje, do início ao fim?**
> ➤ **Adaptação (Jogador):** Descreva o passo a passo desde criar um personagem novo até usá-lo em jogo.
> ➤ **Adaptação (Mestre):** Descreva como você organiza uma mesa nova e reúne/confere as fichas dos jogadores.
> ➤ **Foco (Iniciante):** O que foi mais confuso quando você montou sua primeira ficha? Precisou de ajuda de alguém?

**3. Conte a última vez que isso aconteceu de verdade.** *(técnica do incidente crítico)*
> Descreva uma sessão ou criação de ficha recente: o que deu certo, o que deu errado, onde você travou?

**4. Com que frequência você cria ou refaz fichas, e quantos personagens/mesas costuma manter ao mesmo tempo?**
> *(ajuda a entender volume de uso e reaproveitamento de personagens)*

**5. Que informações da ficha ou da mesa você precisa compartilhar, e com quem?**
> ➤ **Adaptação (Jogador):** Que partes da sua ficha o mestre ou os outros jogadores precisam ver?
> ➤ **Adaptação (Mestre):** Que informações consolidadas da mesa você usa (nível do grupo, recursos, NPCs)?

**6. Como você percebe que uma sessão foi bem organizada em relação às fichas? Há algo que você meça ou note?**
> *(pergunta neutra; só depois aprofunde o tempo/erros)*
> ➤ **Adaptação (Jogador):** Costuma parar o jogo para procurar informação ou refazer conta? Com que frequência?
> ➤ **Adaptação (Mestre):** A sessão já travou por causa de uma ficha incompleta ou com erro de conta? Como foi?

**7. Que situações tornam a execução dessas atividades mais fácil ou mais difícil?**
> ➤ **Adaptação (Jogador):** Preencher a ficha em papel x planilha x app — o que ajuda e o que atrapalha?
> ➤ **Adaptação (Mestre):** Mesa presencial x online muda como você acompanha as fichas?

---

## Parte 2 — Avaliação do Problema

**8. Quais problemas você acha que o processo de criar/gerenciar fichas apresenta?**
> **Dica:** continue perguntando *"Algo mais?"* até esgotar a lista.

Para **cada problema listado**, pergunte:
- Por que o problema existe?
- Como o problema é resolvido agora?
- Como você gostaria de resolvê-lo?

> ➤ **Adaptação (Jogador):** Foque em cálculos manuais (perícias, CD de magia, CA), controle de vida/mana e evolução de nível.
> ➤ **Adaptação (Mestre):** Foque em reunir fichas dispersas, conferir consistência com as regras e visualizar/editar fichas dos jogadores.

---

## Parte 3 — Entendendo o ambiente do sistema

**9. Quem são os participantes do cenário que serão afetados pela implantação do Arkheion?**
> *(jogadores, mestre, eventuais espectadores)*

**10. Qual a função e as responsabilidades de cada participante?**

**11. Onde e como vocês jogam? Como é a conexão com a internet nesse ambiente?**
> *(relevante para responsividade e tolerância a quedas de conexão)*
> ➤ **Adaptação (Jogador):** Se a internet cair no meio da sessão, o que você precisa que não se perca?
> ➤ **Adaptação (Mestre):** Mesas online e presenciais têm necessidades diferentes de conexão?

**12. O processo é apoiado hoje por algum software? Se sim, quais limitações ele apresenta?**
> *(ex.: Fichas de Nimb, app Tormenta 20, Roll20, Owlbear Rodeo, Discord, planilhas)*
> ➤ **Adaptação (Jogador):** O que falta nas ferramentas de ficha que você já usou?
> ➤ **Adaptação (Mestre):** As ferramentas atuais te deixam ver e editar a ficha dos jogadores com facilidade?

**13. A mesa usa regras da casa (homebrew) ou variações das regras oficiais? Como lidam com isso na ficha hoje?**
> *(avalia necessidade de flexibilidade/edição manual sobre os cálculos automáticos)*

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

## Parte 7 — Priorização

**14. Das necessidades que você citou, quais são indispensáveis e quais seriam apenas "bom ter"?**
> Peça para ordenar as 3 mais importantes.

**15. Se o sistema só pudesse entregar UMA coisa bem feita no lançamento, qual deveria ser?**

---

## Encerramento

- Há mais alguém que deveríamos entrevistar? *(ex.: um jogador iniciante, outro mestre)*
- Você aceitaria testar um protótipo e dar retorno mais adiante?
- Podemos entrar em contato para tirar dúvidas?
- Existe algo importante que não perguntamos e que você gostaria de acrescentar?
