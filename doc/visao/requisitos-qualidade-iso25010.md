# Requisitos de Qualidade (ISO/IEC 25010) e Restrições — Arkheion

Este documento reescreve os **requisitos não funcionais (de qualidade)** do Arkheion tomando como guia o **modelo de qualidade de produto da ISO/IEC 25010:2011**, e descreve as **restrições** do projeto.

Para cada requisito de qualidade indica-se a **característica/subcaracterística** da ISO 25010, a **classificação** (Obrigatório/Desejável) e, sobretudo, **como o requisito será medido ou operacionalizado** (quantitativa ou qualitativamente).

> **Modelo adotado:** ISO/IEC 25010:2011 — *Product Quality Model*, com 8 características: Adequação Funcional, Eficiência de Desempenho, Compatibilidade, Usabilidade, Confiabilidade, Segurança, Manutenibilidade e Portabilidade.
> Substitui/expande a seção de RNF do [Documento de Visão](doc-visao.md). A coluna "Origem" rastreia o RNF equivalente (NF01–NF07) do documento de visão.

---

## 1. Eficiência de Desempenho (Performance Efficiency)

### RQ-01 — Tempo de resposta
- **Subcaracterística:** Comportamento em relação ao tempo (*Time behaviour*).
- **Origem:** NF02.
- **Descrição:** As requisições às funcionalidades principais (autenticação, abertura/edição de ficha, cálculos automáticos, operações de mesa) devem responder em tempo adequado à dinâmica de uma sessão de jogo.
- **Classificação:** Obrigatório.
- **Como será medido:** Quantitativo. Tempo de resposta do servidor **p95 ≤ 300 ms** para os endpoints principais, medido com testes de carga automatizados (Locust, já presente nas dependências do backend) simulando uso concorrente, e conferido no painel de rede do navegador. Critério de aceite: 95% das requisições abaixo do limite.

### RQ-02 — Escalabilidade / Capacidade
- **Subcaracterística:** Capacidade (*Capacity*).
- **Origem:** NF07.
- **Descrição:** A arquitetura deve suportar o aumento de carga conforme mais mesas e jogadores são adicionados, sem degradar o tempo de resposta além do limite de RQ-01.
- **Classificação:** Desejável.
- **Como será medido:** Quantitativo. Teste de carga com rampa de usuários concorrentes (ex.: 10 → 100) verificando que o p95 permanece ≤ 300 ms; operacionalizado pela possibilidade de escalar réplicas do backend no Kubernetes (manifestos em `k8s/`). Registra-se o número de usuários simultâneos suportados dentro do limite.

---

## 2. Confiabilidade (Reliability)

### RQ-03 — Disponibilidade
- **Subcaracterística:** Disponibilidade (*Availability*).
- **Origem:** NF06.
- **Descrição:** O sistema deve estar disponível na maior parte do tempo, com janelas de manutenção agendadas e comunicadas.
- **Classificação:** Obrigatório.
- **Como será medido:** Quantitativo. **Disponibilidade mensal ≥ 99%**, calculada como `tempo_no_ar / tempo_total` a partir de monitoramento periódico de um endpoint de *healthcheck* (exclui janelas de manutenção agendadas).

### RQ-04 — Tolerância a falhas e recuperação
- **Subcaracterística:** Tolerância a falhas (*Fault tolerance*) e Recuperabilidade (*Recoverability*).
- **Origem:** NF05.
- **Descrição:** Em caso de perda de conexão durante a edição de uma ficha, o sistema deve tentar reconectar e não perder os dados em edição.
- **Classificação:** Obrigatório.
- **Como será medido:** Qualitativo + teste controlado. Cenário de teste: simular queda de rede durante a edição de uma ficha e verificar que (a) a aplicação sinaliza a perda de conexão, (b) tenta reconectar automaticamente e (c) os dados em edição são preservados e ressincronizados ao reconectar. Critério de aceite: nenhum dado em edição perdido no cenário.

---

## 3. Segurança (Security)

### RQ-05 — Controle de acesso
- **Subcaracterística:** Confidencialidade (*Confidentiality*) e Autenticidade (*Authenticity*).
- **Origem:** NF01.
- **Descrição:** Apenas usuários autenticados podem acessar os recursos protegidos; cada usuário acessa apenas as fichas e mesas a que tem direito.
- **Classificação:** Obrigatório.
- **Como será medido:** Quantitativo. Testes automatizados de API verificando que **100% dos endpoints protegidos** retornam 401/403 sem token JWT válido, e que um usuário não acessa recursos de outro. Autenticação via JWT (djangorestframework-simplejwt) e login Google OAuth.

### RQ-06 — Proteção dos dados em trânsito
- **Subcaracterística:** Integridade (*Integrity*).
- **Origem:** (novo — alinhado à visão: robustez e segurança da comunicação)
- **Descrição:** Os dados trafegados entre cliente e servidor devem ser protegidos contra interceptação e adulteração.
- **Classificação:** Obrigatório.
- **Como será medido:** Qualitativo/verificação. Todo o tráfego deve ocorrer sobre **HTTPS/TLS** (ambiente local via django-extensions + certificado; produção via Nginx). Critério de aceite: nenhum endpoint de dados servido em HTTP puro; verificação por inspeção de requisições e/ou varredura SSL.

---

## 4. Usabilidade (Usability)

### RQ-07 — Clareza e navegabilidade
- **Subcaracterística:** Operabilidade (*Operability*), Reconhecibilidade de adequação (*Appropriateness recognizability*) e Estética da interface (*UI aesthetics*).
- **Origem:** NF04.
- **Descrição:** A interface deve ter organização visual clara, fluxos de navegação intuitivos e fornecer feedback ao usuário em cada ação.
- **Classificação:** Desejável.
- **Como será medido:** Qualitativo. Teste de usabilidade com usuários reais (jogadores/mestres) medindo **taxa de sucesso nas tarefas** (ex.: criar ficha, abrir mesa) e aplicando o questionário **SUS (System Usability Scale)**; meta de SUS ≥ 70. Verificação de que toda ação relevante exibe mensagem de sucesso/erro.

### RQ-08 — Aprendizagem para novos jogadores
- **Subcaracterística:** Apreensibilidade (*Learnability*) e Proteção contra erro do usuário (*User error protection*).
- **Origem:** (novo — atende ao problema central: evasão de novos jogadores)
- **Descrição:** Um jogador iniciante deve conseguir criar e preencher uma ficha básica sem ajuda externa, com os cálculos feitos pelo sistema e validação de entradas inválidas.
- **Classificação:** Desejável.
- **Como será medido:** Qualitativo + quantitativo. Teste com usuários iniciantes medindo **% que concluem a criação de uma ficha de nível 1 sem auxílio** (meta ≥ 80%) e tempo médio da tarefa; validação de campos impede, por exemplo, nível fora de 1–20 (ver CDU de editar ficha).

---

## 5. Compatibilidade (Compatibility) e Portabilidade (Portability)

### RQ-09 — Interface responsiva (multidispositivo)
- **Característica:** Portabilidade — Adaptabilidade (*Adaptability*); apoia a Usabilidade.
- **Origem:** NF03.
- **Descrição:** O layout deve adaptar-se a desktops, tablets e celulares.
- **Classificação:** Desejável.
- **Como será medido:** Quantitativo/verificação. Testes nos *breakpoints* de referência (ex.: ~360 px, ~768 px, ~1024 px) verificando que **não há rolagem horizontal indevida** e que todos os controles permanecem acessíveis e utilizáveis em cada largura.

### RQ-10 — Compatibilidade entre navegadores
- **Característica:** Compatibilidade — Coexistência (*Co-existence*).
- **Origem:** (novo — produto web, visão: navegador compatível)
- **Descrição:** A aplicação deve funcionar corretamente nas versões recentes dos principais navegadores.
- **Classificação:** Desejável.
- **Como será medido:** Qualitativo. Matriz de teste cobrindo as últimas versões de **Chrome, Firefox e Edge**, verificando que os fluxos principais funcionam sem erro visual ou de console.

### RQ-11 — Instalabilidade / Implantação reproduzível
- **Característica:** Portabilidade — Instalabilidade (*Installability*).
- **Origem:** (novo — sistema distribuído, visão: produto web sem instalação pelo usuário)
- **Descrição:** O ambiente deve ser implantável de forma reproduzível, sem exigir instalação pelo usuário final (acesso por navegador).
- **Classificação:** Desejável.
- **Como será medido:** Verificação. Build e subida bem-sucedidos a partir dos artefatos de containerização do repositório (`Dockerfile*`, `docker-compose*.yml`, `k8s/`), em ambiente limpo, sem passos manuais não documentados.

---

## 6. Manutenibilidade (Maintainability)

### RQ-12 — Qualidade e padronização de código
- **Subcaracterística:** Analisabilidade (*Analysability*), Modificabilidade (*Modifiability*) e Testabilidade (*Testability*).
- **Origem:** (novo — alinhado ao histórico do projeto: correção de *code smells* e flake8)
- **Descrição:** O código deve seguir um padrão de estilo e manter cobertura de testes que facilite manutenção e evolução.
- **Classificação:** Desejável.
- **Como será medido:** Quantitativo. **flake8 sem erros** e formatação por black/isort; **cobertura de testes (coverage) ≥ 70%** nos módulos de regra de negócio. Verificação integrada ao fluxo de CI/revisão de código.

---

## 7. Rastreabilidade com os RNF do Documento de Visão

| RQ (ISO 25010) | Característica ISO 25010 | Origem (Doc. Visão) |
| :--- | :--- | :--- |
| RQ-01 Tempo de resposta | Eficiência de Desempenho | NF02 |
| RQ-02 Escalabilidade | Eficiência de Desempenho | NF07 |
| RQ-03 Disponibilidade | Confiabilidade | NF06 |
| RQ-04 Tolerância a falhas | Confiabilidade | NF05 |
| RQ-05 Controle de acesso | Segurança | NF01 |
| RQ-06 Dados em trânsito (TLS) | Segurança | novo |
| RQ-07 Clareza e navegabilidade | Usabilidade | NF04 |
| RQ-08 Aprendizagem (iniciantes) | Usabilidade | novo |
| RQ-09 Interface responsiva | Portabilidade/Usabilidade | NF03 |
| RQ-10 Compatibilidade navegadores | Compatibilidade | novo |
| RQ-11 Instalabilidade/implantação | Portabilidade | novo |
| RQ-12 Qualidade de código | Manutenibilidade | novo |

> *Adequação Funcional* é coberta pelos requisitos funcionais (F01–F08) e seus casos de uso, não sendo repetida aqui.

---

## 8. Restrições

Limitações impostas ao projeto (tecnológicas, de domínio, legais e acadêmicas).

### Tecnológicas
- **RES-01:** O **backend** deve ser desenvolvido em **Python/Django (Django 5.2) com Django REST Framework**, expondo API REST.
- **RES-02:** A **autenticação** deve usar **JWT** (djangorestframework-simplejwt) e suporte a **login via Google OAuth**.
- **RES-03:** O **frontend** deve ser uma aplicação web em **React + TypeScript (build com Vite)**, consumindo a API REST.
- **RES-04:** O **banco de dados** de produção deve ser **PostgreSQL** (SQLite admitido apenas em desenvolvimento).
- **RES-05:** A **comunicação** cliente–servidor deve ocorrer sobre **HTTPS/TLS**; a implantação é **containerizada** (Docker) e orquestrável via **Kubernetes**, com **Nginx** como proxy/entrada.
- **RES-06:** O produto é **web**, acessível por navegador compatível, **sem necessidade de instalação** pelo usuário final.

### De domínio
- **RES-07:** As regras implementadas (atributos, perícias, magias, CA, etc.) devem seguir o sistema **Tormenta 20 — edição Jogo do Ano**.

### Legais / Regulatórias
- **RES-08:** O tratamento de dados pessoais (e-mail, dados de conta e de login Google) deve estar em conformidade com a **LGPD (Lei nº 13.709/2018)**.
- **RES-09:** O sistema deve respeitar os **direitos autorais** do Tormenta 20, utilizando apenas regras/mecânicas necessárias ao funcionamento e **sem reproduzir conteúdo protegido** (textos, arte) do material oficial.

### Acadêmicas / De projeto
- **RES-10:** Desenvolvido como projeto da disciplina (PDS Web), com **escopo e prazos definidos pelo cronograma/gerente do projeto** e equipe reduzida, o que prioriza o MVP das funcionalidades principais.
