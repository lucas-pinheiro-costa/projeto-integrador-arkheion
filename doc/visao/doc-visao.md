# Documento de Visão: Arkheion

**Versão:** 2.0
**Data:** 23/04/2025
**Autor(es):** Agnes Barbosa, João Victor da Fonseca, Lucas Pinheiro, Nathan Cavalcante e Wilson Aguiar
**Organização/Empresa:** TADS - CNAT (Projeto de Desenvolvimento de Sistema Distribuído)

### Histórico da revisão

| Data | Versão | Descrição | Autor(es) |
| :---: | :---- | :---- | :---- |
| 04/11/2024 | 1.0 | Versão inicial do documento. | Agnes Barbosa, Nathan Cavalcante, Wellington Coutinho e Wilson Aguiar. |
| 05/12/2024 | 1.1 | Edição de dados do 4º tópico, Descrição do Ambiente dos Usuário. | Agnes Barbosa. |
| 12/12/2024 | 1.2 | Ajustes de requisitos funcionais e não funcionais. | Agnes Barbosa e Nathan Cavalcante. |
| 23/04/2025 | 2.0 | Revisão do documento de visão e adaptação para o projeto de desenvolvimento de sistema distribuído. | Agnes Barbosa, João Victor da Fonseca, Lucas Pinheiro, Nathan Cavalcante e Wilson Aguiar. |

---

## Parte I: Introdução

### 1.1 Objetivo do Sistema

O Arkheion é uma plataforma web para criação e gerenciamento de fichas de personagens do sistema de RPG de mesa **Tormenta 20**. O documento descreve a visão do produto, seu escopo, usuários e requisitos.

O problema que o software pretende resolver é a **falta de opções de fichas online para Tormenta 20 que sejam fáceis, práticas e intuitivas para novos jogadores**. Hoje, a evasão de novos jogadores é comum por não entenderem alguma regra ou não saberem preencher uma ficha física, e o andamento do jogo é frequentemente interrompido por informações perdidas da campanha ou pela demora em consultar o livro guia.

A proposta de valor principal é oferecer uma plataforma única, resumida, clara e de fácil acesso, que permita aos jogadores gerenciar seus recursos (magias, habilidades, poderes, vida e mana) da melhor forma possível durante a aventura.

---

### 1.2 Escopo do Desenvolvimento do Sistema e Stakeholders

#### 1.2.1 Escopo do Desenvolvimento

- **In-Scope (Incluído):**
  - Autenticação e gerenciamento de conta de usuário (cadastro, edição e exclusão).
  - Gerenciamento de fichas de personagem (criar, editar, visualizar e excluir).
  - Gerenciamento de mesas de jogo (nome, participantes e configurações).
  - Cálculos automáticos de atributos (perícias, habilidades, CD de magias, CA e efeitos de equipamentos).
  - Controle de mana e vida e mudança de nível dos personagens.
  - Interface web responsiva (desktop, tablet e celular).

- **Out-of-Scope (Fora do Escopo):**
  - Integração direta com aplicativos de terceiros (Fichas de Nimb, aplicativo Tormenta 20, Roll20, Owlbear Rodeo, Fantasy Grounds).
  - Suporte a outros sistemas de RPG além do Tormenta 20 (edição Jogo do Ano) nesta fase.
  - Ensino das regras do jogo — assume-se conhecimento prévio do livro de regras.
  - Ferramentas de mapa tático, áudio/vídeo ou videoconferência integradas.

#### 1.2.2 Stakeholders (Partes Interessadas)

| Stakeholder / Papel | Descrição / Responsabilidade | Interesses / Expectativas |
| :--- | :--- | :--- |
| **Equipe de Desenvolvimento** | Projeta, implementa e entrega o sistema distribuído. | Cumprimento do escopo, qualidade técnica e prazos. |
| **Jogador (Usuário Final)** | Utiliza a plataforma para criar e gerenciar fichas de personagem. | Usabilidade, agilidade e estabilidade durante as sessões. |
| **Mestre de Jogo** | Cria e administra mesas; visualiza e edita fichas dos jogadores. | Organização das informações e controle da mesa. |
| **Comunidade de RPG (Tormenta 20)** | Fonte de validação e feedback das regras implementadas. | Fidelidade às regras oficiais e utilidade prática. |

---

## Parte II: Visão Geral do Sistema

### 2.1 Visão e Objetivos do Sistema

#### 2.1.1 Declaração de Visão

- **Para:** jogadores e mestres de RPG de mesa do sistema Tormenta 20.
- **Que:** precisam criar e gerenciar fichas de personagem de forma fácil, prática e intuitiva.
- **O Arkheion:** é uma plataforma web de gerenciamento de fichas de personagem.
- **Que:** centraliza atributos, perícias, magias, habilidades e recursos com cálculos automáticos, de forma resumida, clara e acessível.
- **Diferente de:** fichas físicas em papel e das alternativas concorrentes (Fichas de Nimb e o aplicativo mobile Tormenta 20).
- **Nosso produto:** unifica a criação e a gestão de fichas e mesas de jogo em uma única plataforma web, com automação das regras do Tormenta 20.

#### 2.1.2 Objetivos de Negócio e Métricas

1. **Objetivo 1:** Reduzir o atrito de novos jogadores, permitindo criar e preencher uma ficha completa sem consultar o livro físico durante a sessão.
2. **Objetivo 2:** Manter a comunicação cliente-servidor em torno de 300ms por jogada, garantindo uma experiência ágil.
3. **Objetivo 3:** Garantir disponibilidade de no mínimo 99% do tempo, com janelas de manutenção agendadas.
4. **Objetivo 4:** Automatizar os cálculos de regras (perícias, CD de magias, CA, equipamentos) para eliminar erros manuais de preenchimento.

---

### 2.2 Contexto e Limite do Sistema

Por se tratar de um produto web, não é necessária instalação — os usuários acessam a plataforma por um navegador compatível. O usuário deve ter conhecimento prévio das regras do livro de Tormenta 20 (edição Jogo do Ano).

As sessões envolvem normalmente de 3 a 7 participantes (incluindo o mestre) e duram entre 2 e 6 horas, em ambientes internos (salas de estar ou de jogos) ou online, via plataformas de videoconferência como Meet e Discord.

- **Fronteira Operacional:** O Arkheion gerencia a criação e gestão de fichas, personagens e mesas de jogo, incluindo os cálculos automáticos das regras. Não interfere no mapa tático, na condução narrativa nem na comunicação por voz/vídeo da mesa.
- **Integrações Externas:**
  - Plataformas existentes como `Owlbear Rodeo`, `Roll20`, `Discord` e `Fantasy Grounds` são usadas em paralelo pelos jogadores, mas **não** há integração direta com o Arkheion.
  - Aplicativos como `Fichas de Nimb` e `Tormenta 20` são considerados apenas alternativas concorrentes, sem sincronização de dados.

---

### 2.3 Estrutura Geral do Sistema

O Arkheion é um sistema distribuído organizado em camadas, com frontend web comunicando-se com o backend por meio de APIs.

```
+---------------------------------------------------------------+
|                      Camada de Apresentação                   |
|                (Interface Web Responsiva - SPA)               |
+-------------------------------+-------------------------------+
                                |
                                v
+-------------------------------+-------------------------------+
|                       Camada de Negócio                       |
|   (Autenticação, Fichas, Mesas, Cálculos automáticos de       |
|    regras do Tormenta 20)                                     |
+-------------------------------+-------------------------------+
                                |
                                v
+-------------------------------+-------------------------------+
|                      Camada de Dados / APIs                   |
|              (Banco de Dados e serviços do backend)           |
+---------------------------------------------------------------+
```

O sistema deve ser robusto o suficiente para lidar com interrupções de rede sem perda de dados, e fornecer mensagens de erro claras e úteis em caso de falhas.

---

### 2.4 Características do Usuário

| Perfil do Usuário | Descrição / Responsabilidades | Nível Técnico | Frequência de Uso |
| :--- | :--- | :--- | :--- |
| **Mestre de Jogo** | Cria e administra mesas; visualiza e edita fichas dos jogadores; conduz a sessão. | Médio | Por sessão (semanal/eventual) |
| **Jogador** | Cria, preenche e atualiza a ficha do próprio personagem; consulta recursos durante o jogo. | Baixo / Médio | Por sessão (semanal/eventual) |

> Todos os usuários são jogadores de RPG de mesa, responsáveis por preencher e atualizar fichas, consultar regras e informações do jogo, e coordenar ações durante as sessões.

---

## Parte III: Requisitos do Sistema

### 3.1 Por Subsistema / Componente

#### 3.1.1 Subsistema de Conta e Acesso
- **[CONTA-01]:** Autenticação de usuário no sistema.
- **[CONTA-02]:** Cadastro, visualização, edição e exclusão de conta.

#### 3.1.2 Subsistema de Fichas de Personagem
- **[FICHA-01]:** Criação, edição, visualização e exclusão de fichas.
- **[FICHA-02]:** Cálculo automático de atributos, perícias, habilidades, CD de magias, CA e efeitos de equipamentos.
- **[FICHA-03]:** Controle de mana e vida e mudança de nível do personagem.

#### 3.1.3 Subsistema de Mesas de Jogo
- **[MESA-01]:** Criação de mesa com nome, participantes e configurações iniciais.
- **[MESA-02]:** Alteração de configurações e participantes, e remoção da mesa com os dados associados.

---

### 3.2 Requisitos Funcionais, Requisitos de Qualidade e Restrições

#### 3.2.1 Requisitos Funcionais (RF)

| ID | Nome do Requisito | Descrição | Prioridade |
| :--- | :--- | :--- | :--- |
| **F01** | Autenticação | O usuário autentica-se no sistema. | Alta |
| **F02** | Gerenciamento de conta | Permitir que novos usuários se cadastrem, visualizem e editem suas informações, e excluam suas contas. | Alta |
| **F03** | Gerenciamento de ficha | Criar, editar, visualizar e excluir a ficha do personagem com seus atributos. | Alta |
| **F04** | Gerenciamento de mesa | Criar, configurar, alterar participantes e remover mesas de jogo e dados associados. | Alta |
| **F05** | Informações relevantes | A ficha deve conter todas as informações relevantes para o jogo em fácil acesso. | Alta |
| **F06** | Cálculos automáticos | Calcular automaticamente atributos da ficha conforme modificações temporárias ou permanentes. | Alta |
| **F06.1** | Perícias | Recalcular perícias com base em atributos e modificadores. | Alta |
| **F06.2** | Habilidades | Recalcular habilidades que dependem de atributos ou modificadores. | Alta |
| **F06.3** | CD de Magias | Recalcular o CD de magias com base em habilidades e atributos. | Alta |
| **F06.4** | Classe de Armadura (CA) | Atualizar a CA automaticamente ao modificar equipamentos. | Alta |
| **F06.5** | Equipamentos | Aplicar efeitos de armas, armaduras e itens (CA, resistências, modificadores, sobrecarga e penalidades de armadura pesada). | Alta |
| **F06.6** | Perícia treinada | Indicar treinamento em perícia, ajustando o bônus adequado. | Média |
| **F07** | Controle de mana e vida | Atualizar pontos de mana e vida conforme uso ou restauração. | Alta |
| **F08** | Mudança de nível | Incrementar nível, atribuir pontos de atributo e desbloquear novas habilidades. | Média |

#### 3.2.2 Requisitos de Qualidade / Não Funcionais (RNF)

> A reescrita destes requisitos sob o modelo de qualidade da **ISO/IEC 25010**, com os respectivos critérios de medição/operacionalização, está em [requisitos-qualidade-iso25010.md](requisitos-qualidade-iso25010.md).

| Código | Nome | Descrição | Categoria | Classificação |
| :---: | :---: | :---- | :---: | :---: |
| **NF01** | Controle de acesso | Só usuários autenticados podem acessar o sistema. | Segurança | Obrigatório |
| **NF02** | Tempo de resposta | A comunicação cliente-servidor não deve ultrapassar ~300ms por jogada. | Performance | Obrigatório |
| **NF03** | Interface responsiva | Layout adaptável a desktops, tablets e celulares. | Usabilidade | Desejável |
| **NF04** | Clareza e navegabilidade | Organização visual clara, fluxos intuitivos e feedback ao usuário. | Usabilidade | Desejável |
| **NF05** | Tolerância a falhas | Em caso de perda de conexão, tentar reconectar sem perder dados em edição. | Confiabilidade | Obrigatório |
| **NF06** | Disponibilidade | Sistema disponível no mínimo 99% do tempo, com manutenção agendada. | Operacional | Obrigatório |
| **NF07** | Escalabilidade | Arquitetura capaz de suportar aumento de carga conforme mais mesas e jogadores. | Performance | Desejável |

#### 3.2.3 Restrições

- **[RES-01 - Tecnológica]:** O sistema deve ser desenvolvido como aplicação web distribuída (frontend + backend via API), acessível por navegadores compatíveis, sem necessidade de instalação.
- **[RES-02 - Domínio]:** As regras implementadas devem seguir o livro oficial de Tormenta 20 (edição Jogo do Ano).
- **[RES-03 - Direitos Autorais]:** O sistema deve respeitar os direitos autorais do Tormenta 20, utilizando apenas conteúdo permitido.

---

### 3.3 Interfaces

#### 3.3.1 Interfaces de Usuário (UI)
- Interface web responsiva, com navegação simples e intuitiva entre as seções (fichas, mesas e conta).
- Organização visual clara em todas as telas, com feedback ao usuário e mensagens de erro úteis.

#### 3.3.2 Interfaces de Hardware e Software
- **Hardware:** dispositivos com acesso à internet — desktops, tablets e celulares.
- **Software:** navegadores web compatíveis; backend com banco de dados para persistência das fichas e mesas.

#### 3.3.3 Interfaces de Comunicação
- **Protocolos:** HTTP/HTTPS entre cliente e servidor (API).
- **Segurança de Comunicação:** acesso restrito a usuários autenticados; comunicação sobre HTTPS.

---

## Anexos

### Anexo A: Glossário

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

### Anexo B: Alternativas Concorrentes

1. Fichas de Nimb
2. Tormenta20 (Aplicativo mobile)

### Anexo C: Lista de Riscos

| **Identificador** | **Título** | **Descrição do risco** | **Indicador** | **Gravidade** | **Estratégia de mitigação** | **Plano de contingência** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| R01 | Atraso no desenvolvimento | Desenvolvimento das funcionalidades principais não é concluído no prazo estimado. | Marcos não atingidos, features não implementadas na data prevista, burndown do sprint não cumprido. | Alta | Quebrar funcionalidades em tarefas menores, definir MVP claro, usar metodologias ágeis com sprints curtos. | Redefinir escopo priorizando funcionalidades core, realocação de recursos, extensão de prazos. |
| R02 | Problemas de integração entre frontend e backend | Dificuldades na comunicação entre as camadas da aplicação causando atrasos. | Falhas nos testes de integração, APIs não funcionando conforme esperado, inconsistência de dados. | Alta | Definir contratos de API claros desde o início, implementar testes automatizados de integração, comunicação constante entre equipes. | Revisão dos contratos de API, refatoração de endpoints, testes manuais intensivos. |
| R03 | Mudanças de requisitos durante desenvolvimento | Alterações nos requisitos funcionais impactando o cronograma de desenvolvimento. | Solicitações de mudanças frequentes, retrabalho em funcionalidades já implementadas. | Média | Documentação clara de requisitos, validação constante com stakeholders, processo formal de mudanças. | Congelar escopo temporariamente, avaliar impacto de mudanças, negociar prazos adicionais. |
| R04 | Dependências externas indisponíveis | Bibliotecas, APIs ou serviços externos necessários não estão disponíveis ou são descontinuados. | Bibliotecas não mantidas, APIs com instabilidade, documentação inadequada de terceiros. | Média | Pesquisar alternativas para dependências críticas, manter versões locais de bibliotecas essenciais. | Implementar soluções alternativas, desenvolver funcionalidades internas equivalentes. |
| R05 | Problemas de performance não identificados | Performance inadequada só descoberta em fases tardias do desenvolvimento. | Testes de carga falhando, lentidão reportada em ambiente de homologação, tempo de resposta acima do esperado. | Média | Implementar testes de performance desde o início, monitoramento contínuo, otimização preventiva. | Refatoração de código crítico, otimização de consultas de banco, implementação de cache. |
| R06 | Complexidade do domínio subestimada | A complexidade das regras de negócio de RPG é maior que o inicialmente estimado. | Dificuldade em implementar cálculos automáticos, regras conflitantes, casos edge não previstos. | Alta | Estudo aprofundado das regras do Tormenta 20, consulta com especialistas do domínio, prototipagem de funcionalidades complexas. | Simplificação de regras, implementação incremental de funcionalidades, consultoria externa. |
| R07 | Problemas de compatibilidade entre tecnologias | Incompatibilidade entre versões de frameworks ou tecnologias escolhidas. | Erros de build, conflitos de dependências, funcionalidades não funcionando em conjunto. | Média | Validação prévia de compatibilidade, uso de versões estáveis, documentação de versões utilizadas. | Downgrade/upgrade de versões, refatoração para tecnologias compatíveis. |
| R08 | Dificuldade em testes de sistema distribuído | Testar a comunicação e sincronização entre componentes distribuídos é complexo. | Bugs descobertos apenas em produção, falhas intermitentes em ambiente de desenvolvimento. | Média | Configurar ambientes de teste que simulem a distribuição, testes automatizados de integração, uso de containers. | Intensificar testes manuais, implementar logs detalhados, ferramentas de debugging distribuído. |
| R09 | Escassez de conhecimento técnico especializado | Falta de expertise em tecnologias específicas necessárias para o projeto. | Implementações incorretas, código de baixa qualidade, soluções sub-ótimas. | Média | Capacitação da equipe, mentoria, estudo prévio das tecnologias, documentação técnica detalhada. | Buscar consultoria externa, realocação de tarefas, simplificação de soluções técnicas. |
| R10 | Sobrecarga da equipe de desenvolvimento | Burnout da equipe devido a prazos apertados ou excesso de trabalho. | Queda na produtividade, aumento de bugs, turnover de membros da equipe. | Alta | Distribuição equilibrada de tarefas, definição realista de prazos, pausas regulares entre sprints. | Renegociação de prazos, contratação de recursos adicionais, redefinição de prioridades. |
| R11 | Mudanças na arquitetura durante desenvolvimento | Necessidade de refatorar a arquitetura em fases avançadas do projeto. | Retrabalho extensivo, atraso significativo, código legado difícil de manter. | Alta | Prototipagem da arquitetura, validação early com POCs, revisões arquiteturais periódicas. | Refatoração incremental, manutenção de duas versões temporariamente, extensão de cronograma. |
| R12 | Indisponibilidade de material base oficial | Perda de acesso aos livros e regras oficiais do Tormenta 20 durante desenvolvimento. | Impossibilidade de consultar regras, interrupção no desenvolvimento de funcionalidades específicas. | Média | Adquirir múltiplas cópias físicas e digitais, criar documentação interna resumida das regras essenciais. | Usar versões de backup, consultar comunidade RPG, desenvolvimento baseado em conhecimento prévio da equipe. |
| R13 | Mudanças no material base oficial | Lançamento de erratas, atualizações ou novas edições que alteram regras já implementadas. | Funcionalidades desatualizadas, cálculos incorretos, usuários reportando inconsistências com regras atuais. | Alta | Monitoramento constante de atualizações oficiais, sistema flexível para mudanças de regras, versionamento de regras no sistema. | Implementação rápida de patches, comunicação aos usuários sobre mudanças, manutenção de versões antigas como opção. |
| R14 | Atualização de regras durante desenvolvimento | Mudanças nas regras oficiais do Tormenta 20 que impactam funcionalidades em desenvolvimento. | Retrabalho em cálculos automáticos, invalidação de funcionalidades prontas, conflitos entre versões de regras. | Média | Definir versão base das regras para desenvolvimento, sistema modular para adaptação de regras. | Congelar versão das regras temporariamente, planejar migração gradual, manter compatibilidade com versões anteriores. |
| R15 | Interpretação incorreta de regras complexas | Má compreensão ou implementação errada de regras específicas do Tormenta 20. | Cálculos automáticos incorretos, funcionalidades que não refletem as regras reais, reclamações de usuários experientes. | Alta | Consultoria com especialistas em Tormenta 20, testes com jogadores experientes, validação constante com material oficial. | Correção rápida de implementações, criação de sistema de override para regras especiais, documentação clara das interpretações adotadas. |
| R16 | Falta de feedback dos usuários finais | Desenvolvimento de funcionalidades que não atendem às necessidades reais dos usuários RPG. | Baixa adoção do produto, funcionalidades não utilizadas, interface não intuitiva para jogadores. | Média | Testes de usabilidade com jogadores de RPG, protótipos interativos, envolvimento de mesas de RPG na validação. | Ciclos rápidos de feedback pós-lançamento, programa beta com grupos de RPG, ajustes baseados em analytics de uso. |
| R17 | Problemas de direitos autorais | Uso inadequado de conteúdo protegido por direitos autorais do Tormenta 20. | Processos legais, necessidade de remover funcionalidades, impedimento de lançamento. | Alta | Consulta jurídica prévia, uso apenas de regras públicas, criação de conteúdo próprio quando necessário. | Remoção imediata de conteúdo problemático, negociação de licenças, redesign de funcionalidades conflitantes. |
| R18 | Problemas de versionamento e deploy | Dificuldades na implantação e controle de versões entre diferentes ambientes. | Deploy falhou, inconsistências entre ambientes, rollback problemático. | Média | CI/CD bem configurado, ambiente de staging similar à produção, testes automatizados de deploy. | Deploy manual supervisionado, rollback automático, hotfixes direcionados. |
