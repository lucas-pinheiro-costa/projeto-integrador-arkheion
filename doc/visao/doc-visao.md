# Documento de visão

## Histórico da revisão

| Data | Versão | Descrição | Autor(es) |
| :---: | :---- | :---- | :---- |
| 04/11/2024 | 1.0 | Versão inicial do documento. | Agnes Barbosa, Nathan Cavalcante, Wellington Coutinho e Wilson Aguiar. |
| 05/12/2024 | 1.1 | Edição de dados do 4º tópico, Descrição do Ambiente dos Usuário . | Agnes Barbosa. |
| 12/12/2024 | 1.2 | Ajustes de requisitos funcionais e não funcionais | Agnes Barbosa e Nathan Cavalcante |
| 23/04/2025 | 2.0 | Revisão do documento de visão e adaptação para o projeto de desenvolvimento de sistema distribuído | Agnes Barbosa, João Victor da Fonseca, Lucas Pinheiro, Nathan Cavalcante e Wilson Aguiar |

---

<br>

## 1\. Nome do projeto: <b>Arkheion</b>

<br>

## 2\. Descrição do problema

| Tópico | Descrição |
| :---: | :---- |
| **O problema** | Falta de opções de fichas online para o sistema de RPG Tormenta 20 que seja fácil, prático e intuitivo para novos jogadores. |
| **Afeta** | Jogadores de RPG de mesa. |
| **Cujo impacto é** | Evasão de novos jogadores por não entender alguma regra ou até mesmo não saber como preencher uma ficha física, além de dificultar o processo do jogo que muitas vezes é interrompido por informações perdidas da “campanha” ou pela demora de obter informações no livro guia. |
| **Uma boa solução seria** | Uma plataforma única de forma resumida, clara e de fácil acesso, permitindo que jogadores consigam gerenciar seus recursos da melhor forma possível. |

<br>

## 3\. Glossário

| Termo | Definição | Observação complementar |
| ----- | ----- | ----- |
| RPG | Jogo de interpretação de personagens em que os participantes criam narrativas colaborativas. | Sigla de *Role-Playing Game*. |
| Jogador | Participante que controla um personagem e interage com o mundo do jogo. | Também chamado de “player”. |
| Mestre de Jogo (Mestre) | Responsável por narrar a história, representar NPCs e arbitrar as regras. | Também chamado de *GM* (Game Master) ou narrador. |
| Mesa | Grupo de jogadores e mestre que se reúnem para jogar. | Pode também se referir ao local físico ou à mesa virtual. |
| Sessão | Um encontro de jogo com duração variável (horas ou mais). | Parte de uma aventura ou campanha. |
| Campanha | Série contínua de aventuras interligadas que contam uma grande história. | Pode durar meses ou anos. |
| Aventura | Um arco narrativo com início, meio e fim, podendo durar uma ou mais sessões. | Parte de uma campanha. |
| Personagem | Entidade fictícia do jogo, podendo ser PJ ou NPC. | Representa as ações dos jogadores ou do mestre. |
| Personagem Jogador (PJ) | Personagem controlado por um jogador. | Tem ficha própria e papel ativo na narrativa. |
| Personagem Não Jogável (NPC) | Personagem controlado pelo mestre. | Pode ser aliado, inimigo ou figurante. |
| Ficha de Personagem | Documento com todas as informações do personagem: atributos, perícias, equipamentos, etc. | Pode ser digital ou impressa. |
| Dado | Ferramenta usada para determinar aleatoriedade nas ações, geralmente com formatos como d4, d6, d8, d10, d12 e d20. | A notação “dX” indica o número de lados do dado. |
| Sistema de Jogo | Conjunto de regras e mecânicas que define como o RPG é jogado. | Exemplos: Tormenta20, D\&D, Pathfinder, etc. |

<br>

## 4\. Descrição dos usuários

| Nome | Descrição | Responsabilidades |
| :---: | :---- | :---- |
| Jogadores de RPG de mesa. | Utilizam o produto para organizar e gerenciar as fichas dos personagens de RPG de mesa | • Preencher e atualizar fichas de personagens. <br> • Consultar regras e informações do jogo. <br> • Coordenar ações durante as sessões de jogo.  |

<br>

## 5\. Descrição do ambiente dos usuários

O número de pessoas envolvidas na execução da tarefa varia normalmente entre 3 a 7 jogadores, incluindo o mestre do jogo. Esse número pode mudar dependendo do grupo. As sessões de jogo têm duração entre 2 e 6 horas, com ciclos de tarefas que variam conforme a complexidade das ações dos personagens e a narrativa conduzida pelo mestre.

Os jogadores costumam se reunir em ambientes internos, como salas de estar ou salas de jogos, e também online, utilizando plataformas de videoconferência (Meet, Discord). O espaço deve ser confortável e permitir fácil comunicação entre os participantes.

Atualmente, são usadas plataformas como Owlbear Rodeo, Roll20, Discord e Fantasy Grounds para jogos de RPG de forma online ou não, que oferecem ferramentas para gerenciar fichas de personagens, mapas e outros elementos essenciais. Outros aplicativos, como Fichas de Nimb e Tormenta 20, também são utilizados, mas não é necessário que a plataforma desenvolvida interaja diretamente com eles, sendo apenas adições para o estilo de jogo de casa "mesa".

O principal problema enfrentado pelos usuários é a ausência de uma plataforma que simplifique a criação de fichas de personagens e organize informações de forma acessível para mestres e jogadores. Atualmente, isso está sendo resolvido com o uso de plataformas únicas e integradas que permitam a criação e gestão de fichas de personagens e mesas de jogo. Para os mestres, essas ferramentas incluem funcionalidades como visualização e edição de fichas dos jogadores.

Portanto é necessário um sistema que facilite o acesso a informações sobre seus personagens, como magias, habilidades e poderes, ajudando-os a relembrar e utilizar recursos úteis durante a aventura.

<br>

## 6\. Alternativas concorrentes

1. Fichas de Nimb  
2. Tormenta20 (Aplicativo mobile)

<br>

## 7\. Visão geral do produto

O usuário precisará já ter um conhecimento prévio das regras presente no livro de regras de Tormenta 20, a edição mais atualizada(Jogo do Ano).

Por se tratar de um produto web, não é necessária a instalação. Os usuários apenas precisam acessar a plataforma por meio de um navegador compatível.

* **Desempenho**: deve fornecer uma experiência ágil.

* **Robustez**: deve ser capaz de lidar com interrupções de rede sem causar perda de dados.

* **Tolerância a Erros**: deve fornecer mensagens de erro claras e úteis para o usuário em casos de falhas.

* **Usabilidade**: A interface do usuário deve ser intuitiva e fácil de usar, com uma navegação simples entre as diferentes seções.

<br>

## 8\. Requisitos FUNCIONAIS

| Código | Nome | Descrição |
| :---: | :---: | :---- |
| **F01** | Autenticação | O usuário autentica-se no sistema. |
| **F02** | Gerenciamento de conta | O sistema deve permitir que novos usuários se cadastrem na plataforma, visualizem e editem suas informações, e excluam suas contas. |
| **F03** | Gerenciamento de ficha | O usuário será capaz de cria uma nova ficha do personagem contendo seus atributos. Também poderá editar, visualizar e excluir a ficha. |
| **F04** | Gerenciamento de mesa | O sistema deve permitir que o usuário crie uma nova mesa de jogo, definindo nome, participantes e configurações iniciais. Também poderá alterar as configurações e participantes existentes, ou ainda remover uma mesa e todos os dados associados. |
| **F05** | Informações relevantes | A ficha precisa conter todas as informações relevantes para o jogo em fácil acesso. |
| **F06** | Cálculos Automáticos | O sistema deve calcular automaticamente alguns atributos da ficha do personagem conforme ele os modifica temporária ou permanentemente |
| **F06.1** | Perícias | Com base nos atributos e modificadores, o sistema deve recalcular as perícias conforme o jogador faz alterações. |
| **F06.2** | Habilidades | Habilidades que dependem dos atributos ou modificadores também devem ser recalculadas automaticamente. |
| **F06.3** | CD de Magias | O sistema deve recalcular o CD de magias automaticamente com base nas alterações de habilidades e atributos do personagem. |
| **F06.4** | Classe de Armadura (CA) | A CA deve ser atualizada automaticamente quando o personagem modifica equipamentos, como armaduras. |
| **F06.5** | Equipamentos | Armas, armaduras, itens mágicos, etc. e os efeitos desses equipamentos devem alterar as características da ficha (ex: CA, resistência, modificadores de perícias). Sobrecarga, o sistema deve calcular e aplicar automaticamente as penalidades e condições relacionadas à sobrecarga devido ao equipamento, como penalidades em movimentação. Armadura Pesada deve identificar se o personagem está usando uma armadura pesada e aplicar automaticamente as penalidades relacionadas, como redução de deslocamento. |
| **F06.6** | Perícia treinada | Permitir ao usuário indicar que certa perícia recebeu treinamento, ajustando bônus adequado. |
| **F07** | Controle de Mana e Vida | O usuário poderá atualizar valores de pontos de mana e vida conforme uso ou restauração |
| **F08** | Mudança de nível | O usuário poderá incrementar o nível do seu(s) personagem(ns), atribuir pontos de atributo e desbloquear novas habilidades |
<!-- O RNF abaixo talvez se configure como RF:

| NF05 | Anotação de aventura | O jogador precisa ter um espaço para anotar informações relevantes para o andamento da aventura | Usabilidade | Desejável | -->

<br>

## 9\. Requisitos NÃO-FUNCIONAIS

| Código | Nome | Descrição | Categoria | Classificação |
| :---: | :---: | :---- | :---: | :---: |
| **NF01** | Controle de acesso | Só usuários autenticados podem ter acesso ao sistema | Segurança | Obrigatório |
| **NF02** | Tempo de resposta | A comunicação entre o servidor e o cliente não deve ultrapassar o tempo limite para a jogada, entorno de 300ms | Performance | Obrigatório |
| **NF03** | Interface responsiva | Layout deve adaptar-se corretamente a desktops, tablets e celulares | Usabilidade | Desejável |
| **NF04** | Clareza e navegabilidade | Organização visual clara em todas as telas do sistema, com fluxos de navegação intuitivos e feedback para o usuário | Usabilidade | Desejável |
| **NF05** | Tolerância a falhas | Em caso de perda de conexão, o sistema deve tentar reconectar e não perder dados em edição | Confiabilidade | Obrigatório |
| **NF06** | Disponibilidade | Sistema disponível no mínimo 99% do tempo, com janelas de manutenção agendadas | Operacional | Obrigatório |
| **NF07** | Escalabilidade | Arquitetura capaz de suportar aumento de carga conforme mais mesas e jogadores forem adicionados | Performance | Desejável |

<br>

## 10\. Lista de Riscos

| **Código** | **Descrição do risco** | **Plano de mitigação** |
| :---: | :---: | :---: |
| R01 | Lentidão quando muitos usuários acessam ao mesmo tempo | Realizar testes de desempenho (stress/load), usar balanceadores de carga e serviços escaláveis em nuvem |
| R02 | Falha total se um servidor parar de funcionar | Implementar arquitetura com redundância (failover) e replicação de serviços essenciais |
| R03 | Perda de dados durante a comunicação entre partes do sistema | Utilizar protocolos confiáveis, confirmação de recebimento (ack) e backups frequentes |
| R04 | Erros por falta de alinhamento entre equipes que desenvolvem partes diferentes | Criar documentação técnica padronizada, reuniões frequentes de alinhamento e definição de contratos de API |
| R05 | Mensagens chegando em ordem errada ou com atraso | Usar filas com controle de ordenação (como Kafka), timestamps e lógicas de tolerância à latência |
| R06 | Falhas no funcionamento por causa de internet instável | Garantir funcionamento offline quando possível, uso de cache e reconexão automática |
| R07 | Dificuldade para descobrir a origem de um problema | Implantar monitoramento com logs centralizados, rastreamento distribuído e alertas automatizados |
| R08 | Confusão por usar tecnologias muito diferentes | Definir um conjunto de tecnologias suportadas e treinar a equipe com foco em integração consistente |
| R09 | Testar recursos do sistema pode ser dificultoso | Planejar testes de integração desde o início, usar ambientes de homologação realistas e testes automatizados |
| R10 | Atraso na entrega de funcionalidades-chave | Priorizar funcionalidades com base em valor e risco, usar métodos ágeis e entregas incrementais |
| R11 | Atrasos no cronograma | Estimar prazos com margem de segurança, revisar cronogramas periodicamente e manter comunicação clara |
| R12 | Falta de pessoal qualificado | Incentivar capacitação técnica contínua |
| R13 | Sobrecarga de trabalho das pessoas envolvidas | Distribuir responsabilidades de forma equilibrada, estabelecer limites de carga e reforçar a equipe |
| R14 | Má definição do escopo do projeto | Elaborar termo de escopo claro com participação dos stakeholders e realizar revisões regulares |
| R15 | A solução do sistema ser muito complexa para os usuários | Realizar testes de usabilidade, criar tutoriais e simplificar a interface sempre que possível |
