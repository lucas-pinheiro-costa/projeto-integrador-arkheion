## 10\. Lista de Riscos

| **Código** | **Descrição do risco** | **Probabilidade** | **Impacto** | **Categoria** | **Plano de mitigação** |
| :---: | :---: | :---- | :---: | :---: | :---: |
| **R01** | Atraso na entrega de funcionalidades-chave | Alta | Alto | Cronograma | Reforçar equipe de desenvolvimento e revisar cronograma |
| **R02** | Desempenho e escalabilidade insuficientes | Alta | Médio | Performance | Implementar testes de carga regulares e dimensionamento de infraestrutura em nuvem |
| **R03** | Perda ou corrupção de dados | Baixa | Alto | Técnico/Data | Habilitar backups incrementais diários e validação de integridade de dados |
| **R04** | Mudanças frequentes nos requisitos | Alta | Médio | Projeto | Estabelecer controle de requisitos (change control) e cerimônias ágeis de revisão |
| **R05** | Atrasos no cronograma | Média | Alto | Cronograma | Criar buffer de prazo, acompanhamento diário (daily stand-up) e revisão de milestones |
| **R06** | Falta de pessoal qualificado | Média | Médio | Recursos | Planejar treinamentos internos e parcerias com consultorias especializadas |
| **R07** | Problemas de usabilidade e adoção do usuário final | Alta | Médio | Qualidade/Usabilidade | Conduzir testes de usabilidade com usuários reais e iterar protótipos |
| **R08** | Falta de monitoramento e controle |  |  |  |  |
| **R09** | Comunicação ruim |  |  |  |  |
| **R10** | Sobrecarga de trabalho das pessoas envolvidas |  |  |  |  |
| **R11** | Má definição do escopo do projeto |  |  |  | Desenvolver uma declaração de escopo do projeto e obter a aprovação de todos os steakholders |
| **R12** | Implantação de módulos desnecessários para os usuários |  |  |  | Garantir que apenas os módulos realmente necessários para os usuários serão implantados |
| **R13** | Dimensionamento inadequado do hardware necessário para a implantação do sistema |  |  |  | Fazer um estudo junto ao(s) cliente(s) de como deverá ser a atualização do hardware atual para suportar o sistema |
| **R14** | A solução do sistema ser muito complexa para os usuários |  |  |  | Verificar previamente se a empresa tem condições culturais e estruturais para operar um sistema desta natureza |
| **R15** | O treinamento do sistema para o usuário ser de baixa qualidade |  |  |  | Conhecer previamente o conteúdo do treinamentoe  exigir mudanças no mesmo caso seja identificado má qualidade do mesmo |
| **R16** | Testes do sistema não serem efetivos |  |  |  | Criar um planejamento detalhado dos testes |
| **R17** | Configuração inadequada do software |  |  |  | Validação de todas as adaptações antes do _go live_ (liberação do sistema para a produção) |


### Notas sobre as Categorias
* Técnico / Data: Riscos associados a falhas de software, integração ou perda de dados;
<!-- * Segurança: Ameaças de exploração maliciosa que podem comprometer confidencialidade ou disponibilidade -->
* Performance: Riscos de o sistema não atender a demandas de carga ou resposta em tempo aceitável
<!-- * Externo: Fatores fora do escopo direto do projeto, como mudanças de mercado, fornecedores ou legislação -->
* Projeto e Cronograma: Riscos de gerenciamento que afetam prazos e escopo, incluindo mudanças de requisito e atrasos
* Recursos: Disponibilidade de equipe, competências necessárias e turnover
<!-- * Regulatório / Legal: Conformidade a leis de proteção de dados e normas específicas do setor -->
* Usabilidade/Qualidade: Adoção pelo usuário final e experiência de uso


<!-- 
ORIENTAÇÕES:
1. Identificação dos Riscos
Comece identificando todos os riscos potenciais que podem impactar o sistema. Utilize as seguintes abordagens:
    * Consultas a especialistas: Converse com profissionais experientes para obter insights sobre riscos comuns.

    * Revisão de documentos: Analise requisitos, cronogramas e outros documentos do projeto para identificar possíveis falhas.

Exemplos de riscos comuns:
* Atrasos no cronograma devido a mudanças nos requisitos.
* Falta de recursos humanos qualificados.
* Problemas de integração com sistemas legados.
* Falhas de segurança que expõem dados sensíveis.


2. Classificação dos Riscos
Após identificar os riscos, classifique-os com base em dois critérios principais:
    * Probabilidade de ocorrência: Avalie a chance de o risco se concretizar (baixa, média, alta).
    * Impacto potencial: Determine o efeito que o risco teria sobre o projeto caso ocorra (baixo, médio, alto).
Essa classificação ajuda a priorizar os riscos que exigem atenção imediata.


3. Análise e Priorização dos Riscos
Utilize uma matriz de riscos para visualizar e priorizar os riscos identificados. A matriz cruza a probabilidade de ocorrência com o impacto potencial, permitindo categorizar os riscos em:
    * Críticos: Alta probabilidade e alto impacto.
    * Significativos: Alta probabilidade e impacto médio ou vice-versa.
    * Moderados: Probabilidade e impacto médios.
    * Baixos: Baixa probabilidade e baixo impacto.
Foque inicialmente nos riscos críticos e significativos, desenvolvendo estratégias específicas para mitigá-los.


4. Desenvolvimento de Planos de Mitigação
Para cada risco priorizado, elabore um plano de ação que inclua:
    * Ações preventivas: Medidas para reduzir a probabilidade de ocorrência do risco.
    * Ações corretivas: Procedimentos a serem seguidos caso o risco se concretize.
    * Responsáveis: Designação de membros da equipe para monitorar e executar as ações planejadas.
    * Prazos: Definição de cronogramas para implementação das ações.


5. Documentação da Lista de Riscos
Organize as informações coletadas em uma tabela estruturada.


6. Revisão e Atualização Contínua
A gestão de riscos é um processo contínuo. Revise e atualize a lista de riscos regularmente, especialmente quando houver mudanças significativas no projeto, como:
    * Alterações nos requisitos do sistema.
    * Mudanças na equipe do projeto.
    * Novas tecnologias ou ferramentas adotadas.
    * Feedbacks de testes e validações.
-->