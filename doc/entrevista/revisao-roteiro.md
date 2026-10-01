# Revisão do Roteiro de Entrevista — Justificativas

Documento de apoio que explica **o que foi alterado** no [roteiro de entrevista](roteiro-entrevista.md) e **por quê**. Serve para a equipe entender o raciocínio por trás de cada mudança e decidir se concorda.

---

## 1. Avaliação geral da versão anterior

A versão anterior já era sólida: seguia fielmente a estrutura clássica de elicitação (contexto → problema → ambiente → recapitulação → suposições → solução) e trazia o diferencial pedido — adaptações por stakeholder (Jogador e Mestre).

As oportunidades de melhoria encontradas foram de **três tipos**:

1. **Lacunas de cobertura** — temas relevantes para os requisitos do Arkheion que nenhuma pergunta tocava.
2. **Qualidade das perguntas** — alguns enunciados induziam a resposta (perguntas "levadas").
3. **Ausência de priorização** — o roteiro coletava necessidades, mas não ajudava a ordená-las.

---

## 2. Alterações e justificativas

### 2.1 Orientações ao entrevistador (novo bloco no topo)
**O que:** adicionei um bloco curto de boas práticas (perguntas abertas, não induzir, aprofundar com "por quê/exemplo/algo mais", uma pergunta por vez, não prometer funcionalidades).
**Por quê:** a entrevista será aplicada por estudantes, não por analistas experientes. Sem orientação, é fácil fazer perguntas duplas ou induzir respostas, o que contamina a elicitação. Padroniza a condução entre os dois entrevistadores (Agnes e Nathan).

### 2.2 Perfil do usuário — frequência e dispositivo (novos campos)
**O que:** acrescentei "Com que frequência joga" e "Dispositivo que usa na mesa".
**Por quê:** dão indicadores de **volume de uso** e sustentam diretamente requisitos não funcionais do documento de visão — **NF03 (interface responsiva** em desktop/tablet/celular). Saber se o uso é majoritariamente no celular muda prioridades de UI.

### 2.3 Pergunta de incidente crítico (nova — Q3)
**O que:** "Conte a última vez que isso aconteceu de verdade".
**Por quê:** a *técnica do incidente crítico* é uma das mais eficazes em elicitação. Pedir um caso concreto recente evita respostas idealizadas ("normalmente eu faço...") e revela os pontos reais de atrito, inclusive os que o entrevistado não citaria espontaneamente.

### 2.4 Frequência/volume de fichas (nova — Q4)
**O que:** com que frequência cria/refaz fichas e quantos personagens/mesas mantém.
**Por quê:** ajuda a dimensionar o uso e justifica requisitos de **escalabilidade (NF07)** e a importância do gerenciamento de múltiplas fichas/mesas (F03, F04).

### 2.5 Foco em jogador iniciante (nova caixa de adaptação)
**O que:** caixa **➤ Foco (Iniciante)** e menção no encerramento para entrevistar iniciantes.
**Por quê:** o **problema central** declarado no documento de visão é a *evasão de novos jogadores* por não entenderem regras ou não saberem preencher a ficha. O roteiro anterior não tinha nenhuma pergunta mirando esse perfil — era a lacuna mais importante, dado que é a razão de ser do produto.

### 2.6 Perguntas sobre ambiente e conexão (nova — Q11)
**O que:** onde/como jogam e como é a conexão; o que não pode se perder se a internet cair.
**Por quê:** o documento de visão cita explicitamente **robustez a interrupções de rede sem perda de dados (NF05)** e tempo de resposta (NF02). Nenhuma pergunta investigava isso. É também o tipo de requisito que o usuário não levanta sozinho, mas confirma quando perguntado.

### 2.7 Compartilhamento e acesso às informações (reformulada — Q5)
**O que:** transformei a antiga pergunta sobre "saídas/produtos" (linguagem de negócio, estranha para um hobby) em "que informações você precisa compartilhar e com quem".
**Por quê:** mantém o objetivo original (entender as saídas do processo) numa linguagem natural para o cenário e, de quebra, levanta requisitos de **controle de acesso/permissões (F01, NF01)** — quem pode ver/editar o quê.

### 2.8 Regras da casa / homebrew (nova — Q13)
**O que:** se a mesa usa variações das regras oficiais e como lida com isso.
**Por quê:** os cálculos automáticos (F06) pressupõem as regras oficiais. Se mesas usam homebrew com frequência, isso cria um requisito de **flexibilidade/edição manual** sobre os valores calculados — risco real que vale descobrir na entrevista, não no fim do desenvolvimento.

### 2.9 Redução de perguntas indutoras
**O que:** reescrevi enunciados que já pressupunham o problema. Ex.: "Quanto tempo você perde..." (pressupõe perda) passou a "Como você percebe que uma sessão foi bem organizada...?" com o aprofundamento de tempo/erros **depois**, como sondagem.
**Por quê:** perguntas que embutem a resposta esperada geram viés de confirmação e inflam a importância de problemas que podem não ser reais.

### 2.10 Seção de Priorização (nova — Parte 7)
**O que:** duas perguntas — separar "indispensável" de "bom ter" (estilo MoSCoW) e "se só desse para entregar uma coisa, qual seria".
**Por quê:** elicitar necessidades sem priorizá-las dificulta a definição de **MVP** (mitigação citada no risco R01 do documento de visão). Essas perguntas transferem a priorização para quem tem a dor, não para o palpite da equipe.

### 2.11 Encerramento ampliado
**O que:** incluí pedido de indicação de novos entrevistados (iniciante/outro mestre) e disposição para validar protótipos.
**Por quê:** abre a porta para *amostragem em bola de neve* e para ciclos de validação — alinhado à mitigação do risco R16 (falta de feedback dos usuários finais).

---

## 3. O que foi mantido (e por quê)

- **Estrutura de 6 partes original** e a numeração lógica — é reconhecível e didática.
- **Adaptações por stakeholder** em cada pergunta — era o requisito explícito do exercício e funciona bem.
- **O trio "por que existe / como resolve / como gostaria"** por problema — núcleo da elicitação, mantido intacto.
- **Membros da equipe** conforme sua última edição (Agnes e Nathan).

---

## 4. Rastreabilidade com o documento de visão

| Adição no roteiro | Requisito/risco relacionado |
| :--- | :--- |
| Frequência + dispositivo (perfil) | NF03 (responsividade), NF07 (escalabilidade) |
| Q4 volume de fichas/mesas | F03, F04, NF07 |
| Foco Iniciante | Problema central (evasão de novos jogadores) |
| Q11 ambiente/conexão | NF02 (tempo de resposta), NF05 (tolerância a falhas) |
| Q5 compartilhamento/acesso | F01 (autenticação), NF01 (controle de acesso) |
| Q13 homebrew | F06 (cálculos automáticos) + flexibilidade |
| Parte 7 priorização | R01 (definição de MVP) |
| Encerramento (indicação/protótipo) | R16 (feedback dos usuários) |

---

## 5. Sugestões adicionais (opcionais, não aplicadas)

- **Terceiro stakeholder (Administrador da plataforma):** se a plataforma terá moderação/suporte, vale um roteiro específico. Não incluído porque não consta como stakeholder principal no documento de visão.
- **Teste de usabilidade com protótipo** como etapa seguinte à entrevista, para validar a solução na prática (complementa a Parte 6).
