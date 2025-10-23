# Estrutura Analítica do Projeto

```mermaid

graph TD
    A[Projeto de Melhoria da Interface e Implantação] --> B
    A --> C
    A --> D
    A --> E
    A --> F
    A --> G

    B[1 - Gerenciamento do Projeto] --> B1[1.1 Iniciação e Planejamento]
    B --> B2[1.2 Monitoramento e Controle]
    
    C[2 - Definição e Planejamento] --> C1[2.1 Registro das Partes Interessadas]
    C --> C2[2.2 Definição do Escopo]
    C2 --> C2a[2.2.1 Declaração do Escopo]
    C2 --> C2b[2.2.2 EAP e Dicionário da EAP]
    C --> C3[2.3 Cronograma de Marcos]

    D[3 - Desenvolvimento e Design] --> D1[3.1 Análise de Interfaces]
    D1 --> D1a[3.1.1 Análise Heurística com Lista Eureca]
    D --> D2[3.2 Revisão e Ajuste da Interface]
    D2 --> D2b[3.2.1 Ajuste na Responsividade]

    E[4 - Qualidade e Testes] --> E1[4.1 Planejamento dos Testes]
    E1 --> E1a[4.1.1 Projeto dos Casos de Teste]
    E --> E2[4.2 Execução dos Testes]
    E2 --> E2a[4.2.1 Testes Unitários do Caso de Uso Principal]

    F[5 - Implantação] --> F1[5.1 Preparação do Ambiente]
    F --> F2[5.2 Implantação do Produto na Nuvem Azure]
    F --> F3[5.3 Verificação da Implantação]

    G[6 - Encerramento da Fase] --> G1[6.1 Documentação Final]
    G --> G2[6.2 Aprovação das Entregas]

```

# Dicionário da EAP

### Dicionário da EAP (Versão Simplificada)

| **ID do Pacote** | **Nome do Pacote de Trabalho** | **Descrição do Trabalho** |
| :--- | :--- | :--- |
| **1.0** | **Gerenciamento do Projeto** | Atividades relacionadas à gestão, planejamento e controle do projeto. |
| 1.1 | Iniciação e Planejamento | Formalização do início do projeto e consolidação do planejamento. |
| 1.2 | Monitoramento e Controle | Acompanhamento do progresso e gerenciamento de mudanças. |
| **2.0** | **Definição e Planejamento** | Pacote de trabalho focado na documentação e planejamento do escopo e do tempo. |
| 2.1 | Registro das Partes Interessadas | Identificar e documentar todas as partes interessadas do projeto. |
| 2.2.1 | Declaração do Escopo | Elaborar o documento que descreve em detalhes o escopo do projeto, entregas e exclusões. |
| 2.2.2 | EAP e Dicionário da EAP | Criar a estrutura analítica do projeto e o seu dicionário correspondente. |
| 2.3 | Cronograma de Marcos | Definir e documentar os principais marcos (milestones) do projeto. |
| **3.0** | **Desenvolvimento e Design** | Atividades de análise, revisão e ajuste da interface do usuário. |
| 3.1.1 | Análise Heurística | Realizar a avaliação da interface atual utilizando as heurísticas da lista Eureca. |
| 3.2.1 | Ajuste na Responsividade | Implementar as correções necessárias para garantir a correta exibição em diferentes dispositivos. |
| **4.0** | **Qualidade e Testes** | Pacote de trabalho para garantir a qualidade das entregas através de testes. |
| 4.1.1 | Projeto dos Casos de Teste | Elaborar os casos de teste detalhados para o caso de uso principal do sistema. |
| 4.2.1 | Testes Unitários | Desenvolver e executar testes unitários para o caso de uso principal. |
| **5.0** | **Implantação** | Atividades relacionadas à publicação do produto em ambiente de produção na nuvem. |
| 5.1 | Preparação do Ambiente | Configurar toda a infraestrutura necessária na Azure para a implantação. |
| 5.2 | Implantação do Produto | Realizar o deploy da aplicação no ambiente da nuvem. |
| 5.3 | Verificação da Implantação | Realizar testes de fumaça (smoke tests) para garantir que a implantação foi bem-sucedida. |
| **6.0** | **Encerramento da Fase** | Formalização da conclusão e entrega dos artefatos desta fase do projeto. |
| 6.1 | Documentação Final | Consolidar toda a documentação gerada durante a fase. |
| 6.2 | Aprovação das Entregas | Obter a aprovação formal das entregas com as partes interessadas. |