<!-- O arquivo pode estar com erro de sintaxe -->
<!--  Converter as atividades em horas e ver como fica no gráfico de Gantt
      Usar o MS Project para o gráfico se o Mermaid não der certo -->
<!-- Analisar as sequências de atividades e dependências -->

```mermaid
gantt
  title Cronograma do Projeto Arkheion - Etapa 02
  dateFormat  YYYY-MM-DD
  axisFormat  "%d/%m"

  section 1. Iniciação
    Kickoff do Projeto             :done, ini1, 2025-11-06, 1d
    Definição Escopo e Premissas   :ini2, after ini1, 2d
    Aprovação Termo Abertura       :crit, ini3, after ini2, 1d
    Marco: Início Oficial          :milestone, m1, after ini3, 0d

  section 2. Planejamento
    Cronograma Detalhado           :plan1, after ini3, 3d
    Gerenciamento de Custos        :plan2, after ini3, 3d
    Gerenciamento de Riscos        :crit, plan3, after plan1, 3d
    Marco: Planejamento Concluído  :milestone, m2, after plan3, 0d

  section 3. DevOps & Infra
    Config. Cloud (AWS/Azure)      :devops1, after m1, 4d
    Orquestração Kubernetes        :crit, devops2, after devops1, 6d
    Pipeline CI/CD                 :devops3, after devops2, 4d
    Marco: Ambiente K8s Pronto     :milestone, m3, after devops3, 0d

  section 4. Desenvolvimento
    Design UI/UX                   :des1, after m2, 14d
    Banco de Dados                 :db1, after devops1, 7d
    Backend API REST               :crit, back1, after devops2, 27d
    Frontend (Vue.js/React)        :crit, front1, after des1, 27d
    Marco: Dev Core Finalizado     :milestone, m4, after front1, 0d

  section 5. Qualidade
    Planejamento de Testes         :qa1, after back1, 3d
    Testes API e Unitários         :qa2, after back1, 7d
    Testes Funcionais e Carga      :qa3, after front1, 7d
    Teste de Usabilidade           :qa4, after front1, 4d
    Avaliação Empírica             :crit, qa5, after qa3, 3d
    Marco: QA Finalizado           :milestone, m5, after qa5, 0d

  section 6. Encerramento
    Implantação Final (Prod)       :crit, end1, after qa5, 2d
    Relatório Final e Lições       :end2, after end1, 1d
    Marco: Projeto Entregue        :milestone, m6, after end2, 0d
```
