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

### **2. Lista de Riscos (Requisito 1 - Consolidado com Histórico)**
*Registro de Riscos, incluindo Status (transferido para esta tabela) e referência à Reserva de Custos.*

| ID | Risco Identificado | Área | Impacto Potencial | Status Atual |
| :--- | :--- | :--- | :--- | :--- |
| **R01** | **Compressão da Fase de Correção** (Prazos) | Cronograma | Atraso na entrega final e necessidade de *overtime* (uso da Reserva). | 🔥 **Ativo / Crítico** |
| **R02** | **Rejeição Subjetiva da Interface** (Qualidade) | Escopo | Retrabalho extenso e não planejado (uso da Reserva). | 👁️ **Monitorado** |
| **R03** | **Falha Crítica na Configuração Azure** | Técnico | Tempo e recursos desperdiçados na migração (custo já absorvido). | **✅ Encerrado** |
| **R04** | **Vazamento de Escopo (Scope Creep)** | Escopo | Adição de funcionalidades não previstas (uso da Reserva). | 💤 **Dormante** |
| **R05** | **Dificuldades na integração Frontend/Backend** (Histórico - Etapa 1) | Técnico | Atraso no desenvolvimento. | **Encerrado** |
| **R06** | **Indisponibilidade de um membro da equipe** (Histórico - Etapa 1) | Recursos | Sobrecarga do time. | **Encerrado** |

---

### **3. Análise Qualitativa dos Riscos (Requisito 2)**
*Priorização usando a regra de **20% Críticos, 60% Médios e 20% Baixos** com foco nos Riscos Atuais (R01 a R04).*

| ID | Probabilidade (P) | Impacto (I) | Nota (PxI) | Prioridade | Classificação (Regra 20/60/20) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **R01** | 3 (Alto) | 3 (Alto) | **9** | **ALTA** | **Top 20% (Crítico)** |
| **R03** | 2 (Médio) | 3 (Alto) | **6** | **MÉDIA** | **Faixa dos 60%** |
| **R02** | 2 (Médio) | 2 (Médio) | **4** | **MÉDIA** | **Faixa dos 60%** |
| **R04** | 1 (Baixo) | 1 (Baixo) | **1** | **BAIXA** | **Bottom 20% (Observável)** |

---

### **4. Estratégia de Tratamento dos Riscos (Requisito 3)**
*Planos de resposta definidos, diferenciando Tratamento (Prevenção) e Contingência (Ação Pós-Risco).*

| ID | Estratégia (Tipo) | Plano de Tratamento (Prevenção / Mitigação) | Plano de Contingência (Ação Pós-Risco) |
| :--- | :--- | :--- | :--- |
| **R01** | **Mitigar** | Iniciar a Avaliação Heurística de forma **paralela** e adiantada para garantir tempo de correção. | Se o atraso for inevitável, usar a **Reserva de Contingência (R$ 3.000)** para cobrir *overtime* ou solicitar formalmente um Pedido de Mudança de prazo. |
| **R03** | **Aceitar/Contornar** | **Registro Histórico:** O plano de **"Deploy de Teste" na Azure foi ignorado** devido à falha percebida. O tempo de planejamento foi realocado para a configuração da nova nuvem. | **Ação Executada:** Foi realizada a **migração imediata** para a AWS (ou outra plataforma) e a implantação foi bem-sucedida, **encerrando o risco**. |
| **R02** | **Prevenir** | Formalizar o uso das **10 Heurísticas de Nielsen** no Plano de Qualidade como padrão de aceite técnico, removendo a subjetividade do critério. | Apresentar o **Relatório Técnico Heurístico** como prova da qualidade, e escalar a decisão de aprovação ao patrocinador/professores avaliadores. |
| **R04** | **Aceitar** | Reforçar o limite do **"Desenvolvimento de Novas Funcionalidades Core"** em todas as reuniões de *Sprint Review*. | **Utilizar a Reserva de Contingência (R$ 3.000)** para absorver o custo de tempo do retrabalho em caso de vazamento de escopo inevitável. |

---

### **5. Situação (Status) dos Riscos (Requisito 4)**
*O Status dos riscos foi integrado à Lista de Riscos (Requisito 1), conforme solicitado.*
