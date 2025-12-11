# 🛡️ Plano de Gerenciamento dos Riscos: Projeto Arkheion

**Disciplina:** Gerência de Projetos

**Entrega:** 12 de Dezembro

**Foco:** Gerenciar Riscos da Fase 2 (DevOps e Validação Empírica)

---

### **1. Estrutura de Custos da Reserva (Requisito Adicional)**

| Item de Custo | Valor Total (R$) | Observação |
| :--- | :--- | :--- |
| **Reserva de Contingência** | **R$ 3.000,00** | Alocada para cobrir custos de tempo, retrabalho ou migrações (como a Azure -> AWS). |
| **Linha de Base de Custos (BAC)** | R$ 144.000,00 | Orçamento total simulado (conforme o Exercício de EVM). |

---

### **2. Lista de Riscos (Requisito 1 - Consolidado com Histórico)**
*Registro de Riscos, incluindo Status (transferido para esta tabela) e referência à Reserva de Custos.*

| ID | Risco Identificado | Área | Impacto Potencial | Status Atual |
| :--- | :--- | :--- | :--- | :--- |
| **R01** | **Compressão da Fase de Correção** (Prazos) | Cronograma | Atraso na entrega final e necessidade de *overtime* (uso da Reserva). | 👁️ **Monitorado** |
| **R02** | **Rejeição Subjetiva da Interface** (Qualidade) | Escopo | Retrabalho extenso e não planejado (uso da Reserva). | 👁️ **Monitorado** |
| **R03** | **Falha Crítica na Configuração Azure** | Técnico | Tempo e recursos desperdiçados na migração (custo já absorvido). | **Resolvido** |
| **R04** | **Vazamento de Escopo (Scope Creep)** | Escopo | Adição de funcionalidades não previstas (uso da Reserva). | 💤 **Dormente** |
| **R05** | **Dificuldades na integração Frontend/Backend** (Histórico - Etapa 1) | Técnico | Atraso no desenvolvimento. | **Resolvido** |
| **R06** | **Indisponibilidade de um membro da equipe** (Histórico - Etapa 1) | Recursos | Sobrecarga do time. | **Não ocorrido** |

<!-- REVISÕES PARA SE FAZER NO GERENCIAMENTO DE RISCOS
1. Planos de mitigação e contigência para os riscos mais altos
2. Definir que os riscos médios estão sendo monitorados, recebem atenção para o caso de subirem de gravidade
3. Definir que os riscos baixos estão 'no radar' mas não recebem tanta atenção
-->

<!-- >[!NOTE] -->
<!-- > Legenda dos Status: **PREENCHER** -->



---

### **3. Análise Qualitativa dos Riscos (Requisito 2)**
*Priorização usando a regra de **20% Críticos, 60% Médios e 20% Baixos** com foco nos Riscos Atuais (R01 a R04).*

| ID | Probabilidade (P) | Impacto (I) | Nota (PxI) | Prioridade | Classificação (Regra 20/60/20) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **R01** | 3 (Alto) | 3 (Alto) | **9** | **ALTA** | **Top 20% (Crítico)** |
| **R03** | 2 (Médio) | 3 (Alto) | **6** | **MÉDIA** | **Faixa dos 60%** |
| **R02** | 2 (Médio) | 2 (Médio) | **4** | **MÉDIA** | **Faixa dos 60%** |
| **R04** | 1 (Baixo) | 1 (Baixo) | **1** | **BAIXA** | **Bottom 20% (Observável)** |
<!-- Adicionar os riscos que faltam? R05 e R06 -->

---

### **4. Estratégia de Tratamento dos Riscos (Requisito 3)**
*Planos de resposta definidos, diferenciando Tratamento (Prevenção) e Contingência (Ação Pós-Risco).*

| ID | Estratégia (Tipo) | Plano de Tratamento (Prevenção / Mitigação) | Plano de Contingência (Ação Pós-Risco) |
| :--- | :--- | :--- | :--- |
| **R01** | **Mitigar** | Iniciar a Avaliação Heurística de forma **paralela** e adiantada para garantir tempo de correção. | Se o atraso for inevitável, usar a **Reserva de Contingência (R$ 3.000)** para cobrir *overtime* ou solicitar formalmente um Pedido de Mudança de prazo. |
| **R03** | **Aceitar/Contornar** | **Registro Histórico:** O plano de **"Deploy de Teste" na Azure foi ignorado** devido à falha percebida. O tempo de planejamento foi realocado para a configuração da nova nuvem. | **Ação Executada:** Foi realizada a **migração imediata** para a AWS (ou outra plataforma) e a implantação foi bem-sucedida, **encerrando o risco**. |
| **R02** | **Prevenir** | Formalizar o uso das **10 Heurísticas de Nielsen** no Plano de Qualidade como padrão de aceite técnico, removendo a subjetividade do critério. | Apresentar o **Relatório Técnico Heurístico** como prova da qualidade, e escalar a decisão de aprovação ao patrocinador/professores avaliadores. |
| **R04** | **Aceitar** | Reforçar o limite do **"Desenvolvimento de Novas Funcionalidades Core"** em todas as reuniões de *Sprint Review*. | **Utilizar a Reserva de Contingência (R$ 3.000)** para absorver o custo de tempo do retrabalho em caso de vazamento de escopo inevitável. |
<!-- Adicionar Prevenção e Contingência que falta? Para os riscos R05 e R06 -->


<!-- Não compreendi os textos abaixos dentro do Gerenciamento de Riscos -->
O projeto **NÃO** inclui:

* **Desenvolvimento de Novas Funcionalidades Core:** Foco estrito em UX/UI e implantação.
* **Suporte e Manutenção Contínua:** O projeto encerra-se com a Aprovação Final.
* **Teste de Carga e Desempenho Extensivos:** Limitado a testes básicos de validação da implantação.
* **Implantação em Outras Plataformas:** Estritamente no ambiente **Azure/AWS** (após a migração).

---

### 5. Critérios de Aceitação do Projeto

O projeto será encerrado formalmente quando todos os seguintes critérios forem atendidos:

1.  A **Interface do Usuário** for aprovada pelo Orientador e Product Owner após o ciclo de **Revisão e Ajuste da Interface**.
2.  O **Relatório Técnico de Resultados** dos testes confirmar a correção das falhas nos módulos críticos, e o **Relatório Final Eureca** atestar as melhorias de usabilidade.
3.  A **Implantação na Nuvem (AWS/Azure)** for concluída e os **Testes de Fumaça** forem aprovados.
4.  A **Aprovação Formal das Entregas** for obtida com as partes interessadas.

---

## 6. 🎲 Plano de Gerenciamento de Partes Interessadas (Finalizado)

### Matriz Poder-Interesse

| Quadrante | Estratégia de Engajamento | Stakeholder(s) |
| :--- | :--- | :--- |
| **Alto Poder / Alto Interesse** | **Gerenciar de perto** | Cliente / Product Owner |
| **Alto Poder / Baixo Interesse** | **Manter satisfeito** | Professores avaliadores |
| **Baixo Poder / Alto Interesse** | **Manter informado** | Usuários finais, Equipe de Desenvolvimento |
| **Baixo Poder / Baixo Interesse** | **Monitorar** | Nenhum stakeholder crítico. |

---

### Estratégias de Engajamento

| Stakeholder | Estratégia de Engajamento | Como Manter Informado (O quê, Quando, Como) |
| :--- | :--- | :--- |
| **Cliente / PO** | Apresentar Progresso Tangível (Sprint Review). | Demonstração do incremento do produto, discussão e re-priorização do backlog. **Quando:** Ao final de cada ciclo de desenvolvimento. |
| **Professores** | Demonstrar Aplicação do Conhecimento e Cumprir Prazos. | Entregas de artefatos nos prazos estabelecidos. **Quando:** Conforme a frequência de acompanhamento definida pela disciplina. |

---

### 7. 📝 Termo de Abertura do Projeto (TAP) – Marcos

Os marcos foram consolidados em Sprints para o semestre avaliativo:

| Data | Marco |
| :--- | :--- |
| **19/09/2025** | Kick-off do Projeto e aprovação do TAP. |
| **30/10/2025** | Fim da Sprint 1 – Entrega dos artefatos cobrados para o 1º bimestre. |
| **29/01/2026** | Fim da Sprint 2 – Entrega dos artefatos cobrados para o 2º bimestre. |
| **05/02/2026** | Conclusão da fase de testes integrados, homologação e **Entrega Final**. |
