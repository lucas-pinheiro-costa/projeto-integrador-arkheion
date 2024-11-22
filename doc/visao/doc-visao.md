**Documento de Visão**

**Histórico da Revisão**



|**Data**|**Versão**|**Descrição**|**Autor**|
| - | - | - | - |
|04/11/2024|1\.0|Formalização do README no GitHub, aprovação de design de protótipo de baixa fidelidade do site no Figma.|Agnes Barbosa, Nathan Cavalcante, Fabio Ricardo, Kauan Félix, Wellington Coutinho e Wilson Aguiar.|
|dd/mm/aa aa|1\.1|<breve descrição da revisão>|<autores da revisão>|



1. **Projeto:** Arkheion
1. **Descrição do problema:**



|**O problema de**|*Falta de opções de fichas online para o sistema de RPG Tormenta 20 que integrem funcionalidades de grupo como a formação de “mesa” com formas do “mestre” visualizar e alterar as fichas dos jogadores, que seja fácil, prático e intuitivo para novos jogadores.*|
| - | :- |
|**Afeta**|*Jogadores de RPG de mesa.*|
|**Cujo impacto é**|*Evasão de novos jogadores por não entender alguma regra ou até mesmo não saber como preencher uma ficha física, além de dificultar o processo do jogo que muitas vezes é interrompido por informações perdidas da “campanha” ou pela demora de obter informações no livro guia.*|
|**Uma boa solução seria**|*Uma plataforma única de forma resumida, clara e de fácil acesso, permitindo que tanto jogadores quanto mestres consigam gerenciar seus recursos da melhor forma possível.*|

3. **Descrição dos usuários:**



|**Nome**|**Descrição**|**Responsabilidade**|
| - | - | - |
|*Jogadores de RPG de mesa.*|*Utilizam o produto para organizar e gerenciar as fichas dos personagens, bem como criar partidas de jogo, conhecidas como “mesas de jogo”, de RPG de mesa.*|<p>*Preencher e atualizar fichas de personagens.*</p><p>*Criar e gerenciar mesas de jogo. Consultar regras e informações do jogo.*</p><p>*Coordenar ações durante as sessões de jogo.*</p><p>*Comunicar-se com outros jogadores e o mestre do jogo.*</p>|

4. **Descrição do ambiente dos usuários:**
- *Número de pessoas envolvidas na execução da tarefa? Isso está mudando?*

*Normalmente de 3 a 7 jogadores, incluindo o mestre do jogo. Esse número pode variar dependendo do grupo.*

- *Qual é a duração de um ciclo de tarefas? Qual é o tempo gasto em cada atividade? Isso está mudando?*

*Uma sessão de jogo pode durar de 2 a 6 horas, com ciclos de tarefas variando conforme a complexidade das ações dos personagens e a narrativa do mestre.*

- *Quaisquer restrições ambientais exclusivas: móveis, externas, de aeronaves etc.?*

*Os jogadores geralmente se reúnem em ambientes internos, como salas de estar, salas de jogos ou online através de plataformas de videoconferência. A configuração deve ser confortável e permitir uma fácil comunicação entre os participantes.*

- *Que plataformas de sistema são utilizadas hoje? Plataformas futuras?*

*Atualmente, muitos jogadores utilizam plataformas como Roll20, Discord e Fantasy Grounds para facilitar o jogo online. Essas plataformas oferecem ferramentas para gerenciar fichas de personagens, mapas e outras funcionalidades essenciais para o jogo.*

- *Que outros aplicativos estão em uso? É necessário que o seu aplicativo interaja com eles?*

*Aplicativos como Fichas de Nimb e Tormenta 20 são bons exemplos, mas não há uma necessidade de interação.*

5. **Principais necessidades dos usuários:**
- *Quais são as causas deste problema?*

*A falta de uma plataforma que facilite o ato de fazer a ficha de personagem e que organize o espaço para ficar mais fácil de encontrar informações tanto para mestres quanto para jogadores.*

- *Como ele está sendo resolvido agora?*

*Uma plataforma única e integrada que permita a criação e gestão de fichas de personagens e mesas de jogo. Funcionalidades específicas para mestres, como visualização e edição de fichas dos jogadores.*

- *Que soluções o envolvido ou o usuário deseja?*

*Para o mestre: formas de organizar informações de monstros, ordens de iniciativa, informações de NPCs e a própria ficha dos jogadores.*

*Para os jogadores: facilitar o acesso às informações de personagem, tais como magias, habilidades, poderes, possibilitando até que leiam e lembrem poderes que acabam ficando esquecidos, mas que poderiam ser úteis na aventura.*

6. **Alternativas concorrentes:**

*Fichas de Nimb*

*Tormenta20 (Aplicativo mobile)*

7. **Visão geral do produto:**
- *Esta seção fornece uma visão de nível superior dos recursos, interfaces com outros aplicativos e configurações de sistemas do produto.*
- *Defina as faixas de qualidade para desempenho, robustez, tolerância a erros, usabilidade e características semelhantes que não são capturadas no Conjunto de Recursos.*

  ***Desempenho**: deve fornecer uma experiência ágil.*

  ***Robustez**: deve ser capaz de lidar com interrupções de rede sem causar perda de dados.*

  ***Tolerância a Erros**: deve fornecer mensagens de erro claras e úteis para o usuário em casos de falhas.*

  ***Usabilidade**: A interface do usuário deve ser intuitiva e fácil de usar, com uma navegação simples entre as diferentes seções.*

- *Defina quaisquer requisitos de documentação específicos, incluindo requisitos de manuais do usuário, Ajuda on-line, instalação, rotulação e de embalagem.*

  *Manuais de usuário, o usuário precisará já ter um conhecimento prévio das regras presente no livro de regras de Tormenta 20, a edição mais atualizada(Jogo do Ano).*

  *Para a versão web do produto, não é necessária instalação. Os usuários apenas precisam acessar a plataforma por meio de um navegador compatível.*

8. **Requisitos FUNCIONAIS**



|**Códig o**|**Nome**|**Descrição**|
| :- | - | - |
|*F01*|*Efetuar login do usuário*|*O usuário tem acesso ao jogo e ao sistema.*|
|*F02*|*Permitir que o usuário crie um perfil para vincular a ficha.*|*O personagem criar um perfil para que sua ficha seja vinculado a ele*|
|*F03*|*O usuário deve poder visualizar, editar, atualizar e deletar fichas de personagem.*|*O usuário cria um novo personagem e uma ficha que contenha os atributos do personagem e possa editá-la.*|
|*F04*|*Permitir que o usuário edite suas informações pessoais*|*Permitir que o usuário edite suas informações pessoais a qualquer momento.*|
|*F05*|*Informações*|*A ficha precisa conter todas as informações relevantes para o jogo em fácil acesso.*|
|*F06*|*Cálculos Automáticos.*|<p>*A ficha deve calcular automaticamente:*</p><p>- ***Perícias**: Com base nos atributos e modificadores, o sistema deve recalcular as perícias conforme o jogador faz alterações.*</p><p>- ***Habilidades**: Habilidades que dependem dos atributos ou modificadores também devem ser recalculadas automaticamente.*</p><p>- ***CD de Magias**: O sistema deve recalcular o CD de magias automaticamente com base nas alterações de habilidades e atributos do personagem.*</p><p>- ***Classe de Armadura (CA)**: A CA deve ser atualizada automaticamente quando o personagem modifica equipamentos, como armaduras.*</p>|
|*F07*|*O sistema deve permitir o tracking de **equipamentos.***|*Equipamentos tais como armas, armaduras, itens mágicos, etc. e os efeitos desses equipamentos devem alterar as características da ficha (ex: CA, resistência, modificadores de perícias). Sobrecarga, o sistema deve calcular e aplicar automaticamente as penalidades e condições relacionadas à sobrecarga devido ao equipamento, como penalidades em movimentação. Armadura Pesada deve identificar se o personagem está usando uma armadura pesada e aplicar automaticamente as penalidades relacionadas, como redução de deslocamento.*|
|*F08*|*O sistema deve haver rolagem de dados embutido.*|*Deve ser capaz de realizar as rolagens de ataques, magias, habilidades, dano, etc, na própria ficha, e para iniciativa, deve alterar a ordem dos personagens na tela do escudo do mestre.*|

9. **Requisitos NÃO-FUNCIONAIS**



|**Códig o**|**Nome**|**Descrição**|**Categoria**|**Classificação**|
| :- | - | - | - | - |
|*NF01*|*Controle de acesso Usuário.*|*Só usuários autenticados podem ter acesso ao sistema.*|*Segurança*|*Obrigatório*|
|*NF02*|*Tempo de resposta.*|<p>*A comunicação entre o servidor e o cliente não pode ultrapassar*</p><p>*o tempo limite para a jogada*</p>|*Performance*|*Desejável*|
|*NF03*|*Interface de Ficha Responsiva.*|*A ficha deve ser responsiva, ou seja, deve se ajustar corretamente a diferentes tamanhos de tela (desktop, tablet, celular).*|*Performance*|*Desejável*|
|*NF04*|*Clareza e facilidade de navegação.*|*O design da ficha deve ser claro e fácil de navegar, com todas as informações visíveis e acessíveis de forma eficiente.*|*Performance*|*Desejável*|
|*NF05*|*Anotação de aventura.*|*O jogador precisa ter um espaço para anotar informações relevantes para o andamento da aventura.*|*Usabilidade*|*Desejável*|
|*NF06*|*Integração de Mesas*|*Permite a criação de mesas de RPG, onde o mestre tem acesso a uma visão do "escudo do mestre" com informações gerais sobre os personagens e NPCs (vida, mana, resistências, etc.).*|*Usabilidade*|*Desejável*|
|*NF07*|*Mensagens Privadas*|*Funcionalidade para o mestre enviar mensagens privadas aos jogadores da mesa.*|*Usabilidade*|*Desejável*|

