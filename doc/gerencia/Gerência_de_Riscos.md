# 🛡️ Plano de Gerenciamento dos Riscos: Projeto Arkheion

**Disciplina:** Gerência de Projetos
**Entrega:** 12 de Dezembro (Aula 13)
**Cenário:** Melhoria de Interface e Implantação na Nuvem Azure

Esse documento atende aos seguintes requisitos:

1. Lista de riscos
2. Análise qualitativa dos riscos
3. Estratégia de tratamento dos riscos
4. Situação (status) dos riscos

---

### **1. Lista de Riscos Identificados (Requisito 1)**
*Identificação de eventos incertos que podem impactar os objetivos de Escopo, Prazo e Custo.*

| ID | Risco Identificado | Área | Causa Raiz | Consequência Principal |
| :--- | :--- | :--- | :--- | :--- |
| **R01** | **Compressão da Fase de Correção** | Cronograma | Apenas 1 dia útil reservado entre o relatório de usabilidade e a validação final no cronograma de outubro. | Risco de **atraso no marco de entrega final** (30/10) se houver bugs complexos. |
| **R02** | **Rejeição Subjetiva da Interface** | Escopo/Qualidade | A aprovação da "melhoria de usabilidade" pode ser baseada em gostos pessoais, e não em critérios técnicos objetivos. | Ciclos de retrabalho prolongados e dificuldade em cumprir o **Critério de Aceitação nº 1**. |
| **R03** | **Falha Crítica na Configuração Azure** | Técnico/Custo | Dependência exclusiva do ambiente Azure (exclusão de outras nuvens) e possíveis erros de configuração ou limites de conta. | **Impedimento total** do *deploy* do sistema, falhando no **Critério de Aceitação nº 3**. |
| **R04** | **Vazamento de Escopo (Scope Creep)** | Escopo | Stakeholders solicitarem novas funcionalidades de negócio durante a fase de Design ou Testes. | Consumo inesperado de **recursos** (tempo/custo) em atividades fora do escopo. |

---

### **2. Análise Qualitativa dos Riscos (Requisito 2)**
*Priorização dos riscos baseada em Probabilidade (P) x Impacto (I), aplicando o conceito de **20% Críticos**, **60% Médios** e **20% Baixos**.*

| ID | Probabilidade (P) | Impacto (I) | Nota (PxI) | Prioridade | Classificação (Regra 20/60/20) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **R01** | 3 (Alto) | 3 (Alto) | **9** | **ALTA** | **Top 20% (Crítico)** |
| **R03** | 2 (Médio) | 3 (Alto) | **6** | **MÉDIA** | **Faixa dos 60%** |
| **R02** | 2 (Médio) | 2 (Médio) | **4** | **MÉDIA** | **Faixa dos 60%** |
| **R04** | 1 (Baixo) | 1 (Baixo) | **1** | **BAIXA** | **Bottom 20% (Observável)** |

---

### **3. Estratégia de Tratamento dos Riscos (Requisito 3)**
*Planos de resposta definidos (Prevenir, Mitigar, Transferir ou Aceitar) para os riscos priorizados.*

| ID | Estratégia | Ação de Resposta (Plano Prático) |
| :--- | :--- | :--- |
| **R01** | **Mitigar** | **Ação Imediata:** Iniciar a Avaliação Heurística de forma **paralela e contínua** durante o desenvolvimento. O marco de 27/10 será usado apenas para a formalização do relatório e ajustes finais, não para o início das correções. |
| **R03** | **Mitigar** | Realizar um **Deploy de Teste** (POC - Prova de Conceito) na Azure logo após a configuração inicial (marco de 10/10) para validar credenciais, limites de créditos e conectividade da rede em produção. |
| **R02** | **Prevenir** | Formalizar o uso das **10 Heurísticas de Nielsen** no Termo de Abertura (TAP) como o padrão de aceite. A aprovação da interface será baseada em critérios técnicos objetivos, minimizando a subjetividade. |
| **R04** | **Aceitar** | Não criar planos complexos. Reforçar a seção **"Limites do Escopo"** (Exclusões) em todas as reuniões de status e registrar formalmente qualquer solicitação de mudança. |

---

### **4. Situação (Status) dos Riscos (Requisito 4)**
*Estado atual do risco na data de hoje (08/12/2025), indicando o monitoramento contínuo.*

| ID | Risco | Status Atual | Responsável pelo Monitoramento |
| :--- | :--- | :--- | :--- |
| **R01** | Compressão Cronograma | 🔥 **Ativo / Crítico** | Gerente do Projeto |
| **R03** | Falha Azure | 👁️ **Monitorado** | Tech Lead / DevOps |
| **R02** | Rejeição Interface | 👁️ **Monitorado** | Designer UX |
| **R04** | Vazamento de Escopo | 💤 **Dormante** | Gerente do Projeto |
