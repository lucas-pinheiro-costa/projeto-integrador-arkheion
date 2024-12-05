# Documento de Visão

## Histórico da Revisão

| Data |  Descrição | Autor(es) |
| :-: | - | - |
| 04/11/2024| Versão inicial do documento. |Agnes Barbosa, Nathan Cavalcante, Kauan Félix, Wellington Coutinho e Wilson Aguiar. |
| 05/12/2024| Edição de dados do 4º tópico, Descrição do Ambiente dos Usuário . |Agnes Barbosa. |
|  |  |  |

## 1. Nome do Projeto

**Arkheion**

## 2. Descrição do Problema

| Tópico | Descrição |
| :-: | - |
| **O problema** | Falta de opções de fichas online para o sistema de RPG Tormenta 20 que integrem funcionalidades de grupo como a formação de “mesa” com formas do “mestre” visualizar e alterar as fichas dos jogadores, que seja fácil, prático e intuitivo para novos jogadores. |
| **Afeta** | Jogadores de RPG de mesa. |
| **Cujo impacto é** | Evasão de novos jogadores por não entender alguma regra ou até mesmo não saber como preencher uma ficha física, além de dificultar o processo do jogo que muitas vezes é interrompido por informações perdidas da “campanha” ou pela demora de obter informações no livro guia. |
| **Uma boa solução seria** | Uma plataforma única de forma resumida, clara e de fácil acesso, permitindo que tanto jogadores quanto mestres consigam gerenciar seus recursos da melhor forma possível. |

## 3. Descrição dos Usuários

| Nome | Descrição | Responsabilidades |
| :-: | - | - |
| Jogadores de RPG de mesa. | Utilizam o produto para organizar e gerenciar as fichas dos personagens, bem como criar partidas de jogo, conhecidas como “mesas de jogo”, de RPG de mesa. | <p>- Preencher e atualizar fichas de personagens.</p> <p>- Criar e gerenciar mesas de jogo.</p> <p>- Consultar regras e informações do jogo.</p> <p>- Coordenar ações durante as sessões de jogo.</p> <p>- Comunicar-se com outros jogadores e o mestre do jogo.</p>|

## 4. Descrição do Ambiente dos Usuários  

O número de pessoas envolvidas na execução da tarefa varia normalmente entre 3 a 7 jogadores, incluindo o mestre do jogo. Esse número pode mudar dependendo do grupo. As sessões de jogo têm duração entre 2 e 6 horas, com ciclos de tarefas que variam conforme a complexidade das ações dos personagens e a narrativa conduzida pelo mestre.  

Os jogadores costumam se reunir em ambientes internos, como salas de estar ou salas de jogos, e também online, utilizando plataformas de videoconferência (Meet, Discord). O espaço deve ser confortável e permitir fácil comunicação entre os participantes.  

Atualmente, são usadas plataformas como Owlbear Rodeo, Roll20, Discord e Fantasy Grounds para jogos de RPG de forma online ou não, que oferecem ferramentas para gerenciar fichas de personagens, mapas e outros elementos essenciais. Outros aplicativos, como Fichas de Nimb e Tormenta 20, também são utilizados, mas não é necessário que a plataforma desenvolvida interaja diretamente com eles, sendo apenas adições para o estilo de jogo de casa "mesa".

O principal problema enfrentado pelos usuários é a ausência de uma plataforma que simplifique a criação de fichas de personagens e organize informações de forma acessível para mestres e jogadores. Atualmente, isso está sendo resolvido com o uso de plataformas únicas e integradas que permitam a criação e gestão de fichas de personagens e mesas de jogo. Para os mestres, essas ferramentas incluem funcionalidades como visualização e edição de fichas dos jogadores.  

Portanto são necessárias ações como:  

- **Para o mestre**: formas de organizar informações sobre monstros, ordens de iniciativa, NPCs e fichas dos jogadores.  
- **Para os jogadores**: um sistema que facilite o acesso a informações sobre seus personagens, como magias, habilidades e poderes, ajudando-os a relembrar e utilizar recursos úteis durante a aventura.  

## 6. Alternativas Concorrentes

1. Fichas de Nimb
1. Tormenta20 (Aplicativo mobile)

## 7. Visão Geral do Produto

  O usuário precisará já ter um conhecimento prévio das regras presente no livro de regras de Tormenta 20, a edição mais atualizada(Jogo do Ano).

  Por se tratar de um produto web, não é necessária instalação. Os usuários apenas precisam acessar a plataforma por meio de um navegador compatível.

  **Desempenho**: deve fornecer uma experiência ágil.

  **Robustez**: deve ser capaz de lidar com interrupções de rede sem causar perda de dados.

  **Tolerância a Erros**: deve fornecer mensagens de erro claras e úteis para o usuário em casos de falhas.

  **Usabilidade**: A interface do usuário deve ser intuitiva e fácil de usar, com uma navegação simples entre as diferentes seções.

## 8. Requisitos FUNCIONAIS

| Código | Nome | Descrição |
| :-: | :-: | - |
| **F01** | Efetuar login do usuário | O usuário tem acesso ao jogo e ao sistema. |
| **F02** | Permitir que o usuário crie um perfil para vincular a ficha. | O personagem criar um perfil para que sua ficha seja vinculado a ele |
| **F03** | O usuário deve poder visualizar, editar, atualizar e deletar fichas de personagem. | O usuário cria um novo personagem e uma ficha que contenha os atributos do personagem e possa editá-la. |
| **F04** | Permitir que o usuário edite suas informações pessoais*|*Permitir que o usuário edite suas informações pessoais a qualquer momento. |
| **F05** | Informações relevantes | A ficha precisa conter todas as informações relevantes para o jogo em fácil acesso. |
| **F06** | Cálculos Automáticos. |<p>A ficha deve calcular automaticamente:</p><p>- **Perícias**: Com base nos atributos e modificadores, o sistema deve recalcular as perícias conforme o jogador faz alterações.</p><p>- ***Habilidades**: Habilidades que dependem dos atributos ou modificadores também devem ser recalculadas automaticamente.*</p><p>- **CD de Magias**: O sistema deve recalcular o CD de magias automaticamente com base nas alterações de habilidades e atributos do personagem.</p><p>- **Classe de Armadura (CA)**: A CA deve ser atualizada automaticamente quando o personagem modifica equipamentos, como armaduras.|
| **F07** | O sistema deve permitir o tracking de **equipamentos.** | Equipamentos tais como armas, armaduras, itens mágicos, etc. e os efeitos desses equipamentos devem alterar as características da ficha (ex: CA, resistência, modificadores de perícias). Sobrecarga, o sistema deve calcular e aplicar automaticamente as penalidades e condições relacionadas à sobrecarga devido ao equipamento, como penalidades em movimentação. Armadura Pesada deve identificar se o personagem está usando uma armadura pesada e aplicar automaticamente as penalidades relacionadas, como redução de deslocamento. |
| **F08** | O sistema deve haver rolagem de dados embutido. | Deve ser capaz de realizar as rolagens de ataques, magias, habilidades, dano, etc, na própria ficha, e para iniciativa, deve alterar a ordem dos personagens na tela do escudo do mestre. |

## 9. Requisitos NÃO-FUNCIONAIS

| Código | Nome| Descrição | Categoria | Classificação |
| :-: | :-: | - | :-: | :-: |
| NF01 | Controle de acesso Usuário | Só usuários autenticados podem ter acesso ao sistema | Segurança | Obrigatório |
| NF02 | Tempo de resposta | A comunicação entre o servidor e o cliente não pode ultrapassar o tempo limite para a jogada | Performance | Desejável |
| NF03 | Interface de Ficha Responsiva | A ficha deve ser responsiva, ou seja, deve se ajustar corretamente a diferentes tamanhos de tela (desktop, tablet, celular) | Performance | Desejável |
| NF04 | Clareza e facilidade de navegação |O design da ficha deve ser claro e fácil de navegar, com todas as informações visíveis e acessíveis de forma eficiente | Performance | Desejável |
| NF05 | Anotação de aventura | O jogador precisa ter um espaço para anotar informações relevantes para o andamento da aventura | Usabilidade | Desejável |
| NF06 | Integração de Mesas | Permite a criação de mesas de RPG, onde o mestre tem acesso a uma visão do "escudo do mestre" com informações gerais sobre os personagens e NPCs (vida, mana, resistências, etc.) | Usabilidade | Desejável |
| NF07 | Mensagens Privadas | Funcionalidade para o mestre enviar mensagens privadas aos jogadores da mesa. | Usabilidade | Desejável |
