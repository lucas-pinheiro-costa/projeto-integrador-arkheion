# Estrutura Analítica do Projeto

```mermaid

graph TD

A0[Projeto de Melhoria da Interface e Implantacao] --> A
A0 --> B
A0 --> C
A0 --> D
A0 --> E
A0 --> F

A[1 - Gerenciamento do Projeto]
A --> A1[Iniciacao e Planejamento]
A1 --> A1a[Elaboracao do Termo de Abertura]
A1a --> A1b[Definicao dos Objetivos e Metas]
A1b --> A1c[Identificacao de Papeis e Responsabilidades]
A1c --> A1d[Metodologia de Trabalho]
A1d --> A1e[Planejamento de Prazos e Entregas]

A --> A2[Monitoramento e Controle]
A2 --> A2a[Acompanhamento de Tarefas e Prazos]
A2a --> A2b[Reunioes Periodicas de Status]
A2b --> A2c[Controle de Versionamento]
A2c --> A2d[Gestao de Mudancas e Riscos]

B[2 - Definicao e Planejamento]
B --> B1[Registro das Partes Interessadas]
B1 --> B1a[Identificacao dos Stakeholders]
B1a --> B1b[Analise de Interesse e Influencia]
B1b --> B1c[Elaboracao do Documento Formal]
B1c --> B1d[Validacao com Equipe e Orientador]

B --> B2[Definicao do Escopo]
B2 --> B2a[Revisao das Funcionalidades Existentes]
B2a --> B2b[Definicao das Melhorias na Interface]
B2b --> B2c[Limites do Escopo]
B2c --> B2d[Declaracao do Escopo]
B2d --> B2e[Estrutura Analitica do Projeto]
B2e --> B2f[Dicionario da EAP]

B --> B3[Cronograma de Marcos]
B3 --> B3a[Identificacao das Principais Entregas]
B3a --> B3b[Associacao de Marcos com Datas]
B3b --> B3c[Criacao do Cronograma Visual]

C[3 - Desenvolvimento e Design]
C --> C1[Analise de Interfaces]
C1 --> C1a[Analise Heuristica Eureca]
C1a --> C1b[Identificacao de Problemas de Usabilidade]
C1b --> C1c[Registro de Achados e Recomendacoes]
C1c --> C1d[Priorizacao das Melhorias]

C --> C2[Revisao e Ajuste da Interface]
C2 --> C2a[Redesenho dos Elementos Visuais]
C2a --> C2b[Ajuste de Responsividade]
C2b --> C2c[Testes Visuais e de Navegacao]
C2c --> C2d[Validacao com Orientador]
C2d --> C2e[Registro das Alteracoes]

D[4 - Qualidade e Testes]
D --> D1[Planejamento dos Testes]
D1 --> D1a[Identificacao de Modulos Criticos]
D1a --> D1b[Projeto dos Casos de Teste]
D1b --> D1c[Validacao dos Casos de Teste]
D1c --> D1d[Preparacao do Ambiente de Teste]

D --> D2[Execucao dos Testes]
D2 --> D2a[Testes Unitarios]
D2a --> D2b[Execucao e Analise dos Resultados]
D2b --> D2c[Correcao de Falhas]
D2c --> D2d[Relatorio Tecnico de Resultados]

D --> D3[Avaliacao Heuristica Complementar]
D3 --> D3a[Revisao Pos Ajustes]
D3a --> D3b[Comparativo entre Versoes]
D3b --> D3c[Registro das Melhorias]
D3c --> D3d[Relatorio Final Eureca]

E[5 - Implantacao]
E --> E1[Preparacao do Ambiente]
E1 --> E1a[Configuracao da Infraestrutura Azure]
E1a --> E1b[Criacao de Repositorios e Pipelines]
E1b --> E1c[Configuracao de Variaveis e Permissoes]
E1c --> E1d[Teste de Integracao com Banco de Dados]

E --> E2[Implantacao na Nuvem Azure]
E2 --> E2a[Deploy do Backend]
E2a --> E2b[Deploy do Frontend]
E2b --> E2c[Configuracao de Dominio e SSL]
E2c --> E2d[Testes de Desempenho]

E --> E3[Verificacao da Implantacao]
E3 --> E3a[Testes de Fumaca]
E3a --> E3b[Verificacao de Logs e Monitoramento]
E3b --> E3c[Correcao de Falhas em Producao]
E3c --> E3d[Aprovacao Final da Implantacao]

F[6 - Encerramento da Fase]
F --> F1[Documentacao Final]
F1 --> F1a[Compilacao dos Documentos]
F1a --> F1b[Atualizacao dos Artefatos Tecnicos]
F1b --> F1c[Registro de Metricas de Qualidade]
F1c --> F1d[Relatorio Tecnico Final]

F --> F2[Aprovacao das Entregas]
F2 --> F2a[Revisao com Equipe e Orientador]
F2a --> F2b[Validacao das Metas]
F2b --> F2c[Preparacao para Apresentacao Final]
F2c --> F2d[Registro das Licoes Aprendidas]


```

# Dicionário da EAP

| **ID do Pacote** | **Nome do Pacote de Trabalho**   | **Descrição do Trabalho**                                                                         |
| :--------------- | :------------------------------- | :------------------------------------------------------------------------------------------------ |
| **1.0**          | **Gerenciamento do Projeto**     | Atividades relacionadas à gestão, planejamento e controle do projeto.                             |
| 1.1              | Iniciação e Planejamento         | Formalização do início do projeto e consolidação do planejamento.                                 |
| 1.1.1            | Termo de Abertura do Projeto     | Documento que autoriza formalmente o início do projeto.                                           |
| 1.1.2            | Plano de Gerenciamento           | Consolidar planejamento de escopo, tempo, custo, riscos e comunicações.                           |
| 1.2              | Monitoramento e Controle         | Acompanhamento do progresso e gerenciamento de mudanças.                                          |
| 1.2.1            | Relatórios de Acompanhamento     | Produzir relatórios semanais/mensais com o status do projeto.                                     |
| 1.2.2            | Reuniões de Status               | Conduzir reuniões regulares com a equipe e partes interessadas.                                   |
| **2.0**          | **Definição e Planejamento**     | Pacote de trabalho focado na documentação e planejamento do escopo e do tempo.                    |
| 2.0.1            | Levantamento de Requisitos       | Identificar e documentar requisitos funcionais e não funcionais.                                  |
| 2.1              | Registro das Partes Interessadas | Identificar e documentar todas as partes interessadas do projeto.                                 |
| 2.2              | Planejamento do Escopo           | Definir os elementos do escopo e detalhar as entregas do projeto.                                 |
| 2.2.1            | Declaração do Escopo             | Elaborar o documento que descreve em detalhes o escopo do projeto, entregas e exclusões.          |
| 2.2.2            | EAP e Dicionário da EAP          | Criar a estrutura analítica do projeto e o seu dicionário correspondente.                         |
| 2.3              | Cronograma de Marcos             | Definir e documentar os principais marcos (milestones) do projeto.                                |
| 2.4              | Plano de Comunicação             | Definir canais, frequência e responsáveis pela comunicação entre equipe e stakeholders.           |
| **3.0**          | **Desenvolvimento e Design**     | Atividades de análise, revisão e ajuste da interface do usuário.                                  |
| 3.1              | Análise da Interface Atual       | Estudo e diagnóstico da interface existente para identificação de melhorias.                      |
| 3.1.1            | Análise Heurística               | Avaliar a interface atual utilizando as heurísticas da lista Eureca.                              |
| 3.1.2            | Relatório de Avaliação           | Documentar achados e recomendações de melhorias de UX.                                            |
| 3.2              | Design e Ajustes                 | Implementar melhorias visuais, responsividade e acessibilidade.                                   |
| 3.2.1            | Ajuste na Responsividade         | Implementar as correções necessárias para garantir a correta exibição em diferentes dispositivos. |
| 3.3              | Validação com Usuário            | Realizar testes de usabilidade e coletar feedback dos usuários.                                   |
| **4.0**          | **Qualidade e Testes**           | Pacote de trabalho para garantir a qualidade das entregas através de testes.                      |
| 4.1              | Planejamento dos Testes          | Definir escopo, ambiente e critérios de aceitação dos testes.                                     |
| 4.1.1            | Projeto dos Casos de Teste       | Elaborar os casos de teste detalhados para o caso de uso principal do sistema.                    |
| 4.2              | Execução dos Testes              | Executar testes unitários, de integração e de aceitação.                                          |
| 4.2.1            | Testes Unitários                 | Desenvolver e executar testes unitários para o caso de uso principal.                             |
| 4.2.2            | Testes de Integração             | Garantir a compatibilidade entre módulos e componentes do sistema.                                |
| 4.3              | Relatório de Qualidade           | Consolidar resultados e indicadores de cobertura dos testes realizados.                           |
| **5.0**          | **Implantação**                  | Atividades relacionadas à publicação do produto em ambiente de produção na nuvem.                 |
| 5.1              | Preparação do Ambiente           | Configurar toda a infraestrutura necessária na Azure para a implantação.                          |
| 5.1.1            | Plano de Rollback                | Documentar os procedimentos de reversão da implantação em caso de falha.                          |
| 5.2              | Implantação do Produto           | Realizar o deploy da aplicação no ambiente da nuvem.                                              |
| 5.3              | Verificação da Implantação       | Realizar testes de fumaça (smoke tests) para garantir que a implantação foi bem-sucedida.         |
| 5.4              | Manual de Instalação e Uso       | Produzir guia técnico e manual do usuário final.                                                  |
| **6.0**          | **Encerramento da Fase**         | Formalização da conclusão e entrega dos artefatos desta fase do projeto.                          |
| 6.1              | Documentação Final               | Consolidar toda a documentação gerada durante a fase.                                             |
| 6.2              | Aprovação das Entregas           | Obter a aprovação formal das entregas com as partes interessadas.                                 |
| 6.3              | Reunião de Encerramento          | Avaliar o desempenho e registrar lições aprendidas.                                               |
| 6.4              | Arquivamento do Projeto          | Garantir que todos os documentos e artefatos estejam devidamente armazenados.                     |
