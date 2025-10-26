# Relatório de Avaliação Heurística - Arkheion

## 1. Introdução

### 1.1 Objetivo

Este relatório apresenta os resultados da avaliação heurística, utilizando a técnica Eureca, da interface do sistema Arkheion, identificando problemas de usabilidade e propondo melhorias.

### 1.2 Metodologia

A avaliação foi realizada com base nos passos da técnica Eureca (Matos et al., 2025), usando como instrumento de apoio a lista de diretrízes Eureca (Matos et al., 2024)

### 1.3 Escopo da Avaliação

- **Sistema:** Arkheion
- **Data da avaliação:** [Data]
- **Avaliador(es):** [Nome(s)]
- **Versão avaliada:** [Versão]

## 2. Resumo Executivo

### 2.1 Problemas Identificados por Tela

- **Dashboard:** [Número] problemas
- **Personagens:** [Número] problemas
- **Criar Ficha:** [Número] problemas
- **Ficha:** [Número] problemas
- **Homebrew:** [Número] problemas

### 2.2 Distribuição por Gravidade

- **Gravidade Alta:** [Número] problemas
- **Gravidade Média:** [Número] problemas
- **Gravidade Baixa:** [Número] problemas

## 3. Problemas Identificados por Tela

### 3.1 Dashboard

![Dashboard](telas/dashboard.png)

#### Problema T1-001

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T1-001                                       |
| **Descrição**            | O nome do sistema "Arkheion" no canto superior esquerdo é apresentado como texto simples, idêntico aos outros links de navegação. Não há um logotipo distinto para o sistema. |
| **Print**                | ![Print T1-001](prints/nathan/t1-001.png)                |
| **Heurística Violada**   | FM15 - Identidade visual. O aplicativo deve conter uma identidade visual (marca gráfica) para construir e reforçar a marca do produto.                |
| **Sugestão de Melhoria** | Criar uma marca gráfica (logotipo) para o "Arkheion" e posicioná-la no canto superior esquerdo, substituindo o texto simples.             |
| **Gravidade**            | Baixa                                         |
| **Esforço**              | Leve                                     |

#### Problema T1-002

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T1-002                                       |
| **Descrição**            | Botões do cabeçalho do site somem ao diminuir o tamanho da tela |
| **Print**                | ![Print T1-002](prints/nathan/t1-002.png)           |
| **Heurística Violada**   | PD3 - Responsividade. A interface deve "responder ao tamanho da tela e adequar a quantidade de informação, dependendo do dispositivo" . O desaparecimento dos botões é uma falha nessa adequação.                |
| **Sugestão de Melhoria** | Implementar um "menu hambúrguer" (ícone de três linhas) em telas menores. Este menu deve agrupar os links de navegação (Homebrew, Personagens) e o link de perfil (nathan cavalcante) para garantir que fiquem acessíveis.            |
| **Gravidade**            | Alta                                        |
| **Esforço**              | Moderado                                         |

#### Problema T1-003

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T1-003                                       |
| **Descrição**            | Na seção "Principais Características", os ícones usados para "20+ Classes", "Múltiplas Raças", "Sistema de Poderes" e "Cenário Rico" são ícones genéricos (placeholder) e inadequados. |
| **Print**                | ![Print T1-003](prints/nathan/t1-003.png)           |
| **Heurística Violada**   | CO4 - Metáfora e FM5 - Consistência externa. O uso de ícones que não representam o mundo real e quebram convenções universais.               |
| **Sugestão de Melhoria** | Substituir os ícones placeholder por metáforas que representem visualmente cada característica. (Ex: um ícone de "espada/escudo" para Classes; "silhuetas de personagens" para Raças; "mão com magia" para Poderes; "mapa antigo" para Cenário).             |
| **Gravidade**            | Alta                                       |
| **Esforço**              | Leve                                       |

#### Problema T1-004

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T1-004                                       |
| **Descrição**            | A barra de navegação principal ("Arkheion", "Homebrew", "Personagens") não fornece nenhuma indicação visual de qual página ou seção está ativa no momento. O usuário não sabe onde está na arquitetura do site. |
| **Print**                | ![Print T1-004](prints/nathan/t1-004.png)           |
| **Heurística Violada**   | AC7 - Contextualização de página. A diretriz exige "Deixar evidentes informações contextuais sobre a página atual... para auxiliar usuários a entenderem onde estão no site ou aplicativo" .                |
| **Sugestão de Melhoria** | Implementar um estado "ativo" para o link da página atual. Isso pode ser feito alterando a cor de fundo, o peso da fonte (bold) ou adicionando um sublinhado ao link da página em que o usuário se encontra (neste caso, "Arkheion").             |
| **Gravidade**            | Alta                                        |
| **Esforço**              | Leve                                       |

#### Problema T1-005

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T1-005                                       |
| **Descrição**            | A hierarquia da informação na tela é ineficiente para um usuário logado. A seção "O que é Tormenta 20?" (informação genérica) é apresentada acima das ações principais ("Ver Minhas Fichas"), forçando o usuário recorrente a rolar a tela para acessar suas funções mais importantes. |
| **Print**                | ![Print T1-005](prints/nathan/t1-005.png)           |
| **Heurística Violada**   | FM2 - Hierarquia da informação. A diretriz orienta a distribuir a informação da mais relevante para a menos relevante . Para um usuário logado, as ações são mais relevantes que a descrição do sistema.                |
| **Sugestão de Melhoria** | Inverter a ordem das seções: posicionar a seção "Bem-vindo de volta, nathan!" (com os botões de ação) acima da seção "O que é Tormenta 20?".             |
| **Gravidade**            | Média                                        |
| **Esforço**              | Leve                                       |

### 3.2 Personagens

![Personagens](telas/personagens.png)

#### Problema T2-001

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T2-001                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T2-001](prints/nathan/t2-001.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Média                                        |
| **Esforço**              | Moderado                                     |

#### Problema T2-002

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T2-002                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T2-002](prints/nathan/t2-002.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Baixa                                        |
| **Esforço**              | Leve                                         |

### 3.3 Criar Ficha

![Criar Ficha - Parte 1](telas/criar-ficha-1.png)

![Criar Ficha - Parte 2](telas/criar-ficha-2.png)

#### Problema T3-001

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T3-001                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T3-001](prints/nathan/t3-001.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Baixa                                        |
| **Esforço**              | Leve                                         |

#### Problema T3-002

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T3-002                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T3-002](prints/nathan/t3-002.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Alta                                         |
| **Esforço**              | Grande                                       |

### 3.4 Ficha

![Ficha](telas/ficha.png)

#### Problema T4-001

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T4-001                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T4-001](prints/nathan/t4-001.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Alta                                         |
| **Esforço**              | Leve                                         |

#### Problema T4-002

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T4-002                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T4-002](prints/nathan/t4-002.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Média                                        |
| **Esforço**              | Moderado                                     |

### 3.5 Homebrew

![Homebrew Parte 1](telas/homebrew-1.png)

![Homebrew Parte 2](telas/homebrew-2.png)

![Homebrew Parte 3](telas/homebrew-3.png)

#### Problema T5-001

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T5-001                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T5-001](prints/nathan/t5-001.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Alta                                         |
| **Esforço**              | Moderado                                     |

#### Problema T5-002

| Campo                    | Informação                                   |
| ------------------------ | -------------------------------------------- |
| **ID**                   | T5-002                                       |
| **Descrição**            | [Descrição detalhada do problema encontrado] |
| **Print**                | ![Print T5-002](prints/nathan/t5-002.png)           |
| **Heurística Violada**   | [1-10] - [Nome da heurística]                |
| **Sugestão de Melhoria** | [Proposta específica de solução]             |
| **Gravidade**            | Média                                        |
| **Esforço**              | Grande                                       |

### Legenda de Gravidade:

- **Alta:** Problema que impede ou dificulta significativamente a realização de tarefas
- **Média:** Problema que causa frustração ou demora na realização de tarefas
- **Baixa:** Problema menor que não afeta significativamente a usabilidade

### Legenda de Esforço:

- **Leve:** Alteração simples, requer poucas horas de desenvolvimento
- **Moderado:** Alteração de complexidade média, requer alguns dias de desenvolvimento
- **Grande:** Alteração complexa, requer semanas de desenvolvimento ou reestruturação

---

**Data do relatório:** [Data]
**Versão do documento:** 1.0

## Instruções para Preenchimento

### Para adicionar prints:

1. Salve as capturas de tela na pasta `prints/`
2. Nomeie os arquivos seguindo o padrão: `[tela]-[numero].png` (ex: `t1-001.png`)
3. Referencie na tabela usando a sintaxe: `![Print ID](prints/nome-arquivo.png)`

### Para adicionar novas telas:

1. Copie a estrutura da seção 3.X
2. Renomeie para o próximo número
3. Ajuste os IDs dos problemas (ex: T4-001, T4-002...)
