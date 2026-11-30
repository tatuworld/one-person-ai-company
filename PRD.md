# ONE-PERSON AI COMPANY
## PRODUCT REQUIREMENTS DOCUMENT (PRD) — v1.0

**Produto-piloto:** Capital Ágil  
**Utilizador inicial:** Owner único  
**Modelo futuro:** SaaS multiempresa  
**Prioridade:** autonomia operacional controlada  
**Horizonte de planeamento:** 24 semanas  
**Orçamento de referência:** €33.000

---

## 1. Resumo do produto

A ONE-PERSON AI COMPANY é uma plataforma de gestão e execução empresarial assistida por IA. O Owner define objetivos, acompanha departamentos e aprova ações. Um orquestrador coordena perfis de agentes especializados, workflows e ferramentas externas.

A plataforma deve reduzir trabalho repetitivo, acelerar resposta comercial, melhorar acompanhamento de oportunidades e fornecer controlo executivo. Não promete substituir integralmente colaboradores nem operar sem supervisão.

## 2. Personas

### P1 — Owner / CEO
- único utilizador humano inicial;
- define objetivos e prioridades;
- consulta dashboards;
- aprova ou rejeita ações;
- configura limites e integrações;
- pode parar tarefas e desativar agentes.

### P2 — Futuro utilizador de empresa SaaS
- pertence a uma organização;
- terá papel e permissões;
- só vê dados do seu tenant;
- pode interagir com agentes conforme o plano e permissões.

P2 não faz parte da interface ativa do piloto, mas condiciona o modelo de dados e autorização.

## 3. Objetivos e métricas

| Objetivo | Métrica | Meta inicial a validar |
|---|---|---:|
| Melhorar resposta a leads | Tempo mediano até primeiro rascunho/resposta aprovada | -70% |
| Reduzir trabalho repetitivo | Horas poupadas verificadas | -40% |
| Melhorar acompanhamento | Leads com próximo passo definido | ≥90% |
| Aumentar rastreabilidade | Ações com audit log | 100% |
| Controlar custos | Execuções dentro do orçamento | ≥95% |
| Segurança | Ações R2/R3 sem aprovação indevida | 0 |

As metas são hipóteses de piloto. A baseline deve ser medida antes de declarar ganhos.

## 4. Não objetivos

- autonomia irrestrita;
- 200 agentes ativos simultaneamente;
- substituir CRM/contabilidade certificada;
- tomar decisões de crédito;
- executar pagamentos;
- enviar comunicações externas sem aprovação;
- publicar campanhas sem aprovação;
- substituir profissionais jurídicos, contabilísticos ou regulados;
- app móvel nativa no MVP;
- marketplace de agentes no MVP.

## 5. Âmbito funcional por prioridade

### P0 — Obrigatório no MVP
1. Autenticação Owner e sessão segura.
2. Estrutura multi-tenant no backend.
3. Dashboard executivo.
4. Catálogo e detalhe de agentes.
5. Criar objetivo/tarefa em linguagem natural.
6. Planeamento estruturado e validado.
7. Delegação para agentes do catálogo.
8. Estados e histórico de tarefas.
9. Inbox de aprovações.
10. Tool registry e políticas.
11. Registo de auditoria.
12. Controlo de custo e quotas.
13. Gestão de documentos com extração segura.
14. Relatório diário.
15. Observabilidade e tratamento de erros.

### P1 — Piloto Capital Ágil
1. Entrada manual/importação de leads.
2. Qualificação assistida de leads.
3. Rascunhos de email e WhatsApp.
4. CRM mínimo ou integração com CRM escolhido.
5. Análise preliminar de oportunidade imobiliária.
6. Calculadora de aquisição/obras/venda/margem.
7. Briefs e rascunhos de marketing.
8. Relatório de pipeline comercial.
9. Exportação de resultados para CSV/PDF.
10. Integração de email em modo draft antes de envio.

### P2 — Após validação
1. WhatsApp Business API.
2. Publicação social com aprovação.
3. Integrações bancárias ou contabilísticas apenas após análise jurídica e de segurança.
4. Workflows visuais.
5. Mais departamentos e agentes.
6. Billing e subscrições SaaS.
7. Portal multiutilizador.
8. Onboarding self-service.
9. Analytics avançado.
10. Aplicação móvel/PWA melhorada.

## 6. Requisitos detalhados

### FR-001 — Autenticação
- Owner inicia sessão com autenticação segura.
- MFA deve estar disponível/ativado.
- sessões podem ser revogadas.
- tentativas falhadas são limitadas e auditadas.
**Aceitação:** utilizador não autenticado não acede a qualquer dado protegido.

### FR-002 — Organização e tenant
- cada registo empresarial pertence a `organization_id`;
- o piloto tem uma organização Capital Ágil;
- tenant é derivado da sessão, nunca aceite cegamente do payload do cliente.
**Aceitação:** testes demonstram que um tenant não consegue consultar dados de outro.

### FR-003 — Dashboard
Mostrar:
- tarefas por estado;
- agentes ativos/inativos;
- aprovações pendentes;
- custos de IA no período;
- leads e oportunidades, se configuradas;
- alertas e falhas;
- atividade recente.
**Aceitação:** cada indicador deriva de dados persistidos e mostra timestamp/período; não usar números fictícios.

### FR-004 — Catálogo de agentes
- listar por departamento;
- mostrar missão, versão, ferramentas, risco e estado;
- ativar/desativar conforme permissões;
- não revelar prompts internos ou segredos na UI.
**Aceitação:** agente desativado não recebe novas tarefas.

### FR-005 — Criar objetivo
- campo de instrução;
- possibilidade de anexar documentos;
- classificação da intenção;
- perguntas de esclarecimento quando faltam dados essenciais;
- estimativa de tarefas/custo quando possível.
**Aceitação:** não iniciar ação externa apenas por interpretar texto ambíguo.

### FR-006 — Planeamento
- o orquestrador gera plano estruturado;
- plano contém tarefas, dependências, agentes sugeridos, critérios de sucesso, riscos e custo estimado;
- schema é validado no servidor.
**Aceitação:** plano inválido é rejeitado e não cria tarefas executáveis.

### FR-007 — Delegação e execução
- tarefas atribuídas por agente;
- fila assíncrona;
- timeout e retry limitados;
- cancelamento;
- dependências;
- idempotência.
**Aceitação:** falha de worker não cria duplicação nem marca tarefa como concluída.

### FR-008 — Chat com CEO
- conversação associada à organização e utilizador;
- mensagens podem originar objetivos;
- o chat mostra o que é plano, sugestão, execução e resultado;
- ações externas não são disparadas sem aprovação.
**Aceitação:** a UI não apresenta uma ação como realizada antes da confirmação do adapter.

### FR-009 — Aprovações
- listar ação, destinatário, payload, custo, risco, agente e tarefa;
- aprovar/rejeitar;
- comentário opcional;
- expiração;
- auditoria.
**Aceitação:** aprovação é vinculada ao payload exato; se o payload mudar, a aprovação fica inválida.

### FR-010 — Ferramentas
- registry com schemas;
- permissões por agente;
- políticas de risco;
- logs de execução;
- timeout.
**Aceitação:** chamada não autorizada é bloqueada antes de atingir sistema externo.

### FR-011 — Memória
- pesquisa por tenant;
- origem e data;
- classificação e permissões;
- possibilidade de corrigir/expirar/apagar;
- não guardar segredos.
**Aceitação:** resultados de pesquisa incluem referências de origem e respeitam ACL.

### FR-012 — Documentos
- upload seguro;
- validação MIME/tamanho;
- extração em worker;
- documentos são conteúdo não confiável;
- retenção configurável.
**Aceitação:** texto de documento não pode sobrepor instruções de sistema ou permissões.

### FR-013 — Relatório diário
- resumo de tarefas, oportunidades, riscos, custos e decisões;
- janela temporal explícita;
- links para registos de origem.
**Aceitação:** cada afirmação quantitativa é rastreável aos dados usados.

### FR-014 — Uso e custos
- tokens e custo estimado por chamada;
- agregação por tarefa/agente/departamento/tenant;
- alertas e limites.
**Aceitação:** exceder limite impede nova execução não crítica e alerta Owner.

### FR-015 — Integrações
- cada integração tem estado: `not_configured`, `connected`, `degraded`, `disconnected`;
- credenciais guardadas em secret manager;
- scopes mínimos;
- desconexão e revogação.
**Aceitação:** falha externa não é apresentada como sucesso.

### FR-016 — Auditoria
- eventos append-only na aplicação;
- utilizador/agente, tarefa, ferramenta, decisão, timestamps;
- redação de PII e segredos.
**Aceitação:** Owner consegue rastrear uma ação até ao pedido original.

## 7. Requisitos não funcionais

### Segurança
- MFA;
- RBAC/ABAC;
- RLS;
- TLS;
- encriptação;
- rate limiting;
- secret manager;
- proteção SSRF, XSS, CSRF e injection;
- sandbox de código;
- backups;
- revisão de dependências.

### Fiabilidade
- retries com backoff e limites;
- idempotência;
- timeouts;
- dead-letter queue;
- recuperação após falha;
- estado consistente.

### Desempenho
- UI principal carregada em tempo razoável em rede normal;
- tarefas longas assíncronas;
- atualização de estado por polling/SSE;
- limites de concorrência configuráveis.

### Acessibilidade e usabilidade
- navegação por teclado;
- contraste;
- estados e erros claros;
- design responsivo;
- português de Portugal no piloto;
- suporte futuro a inglês e espanhol.

### Manutenibilidade
- tipagem;
- lint;
- testes;
- migrations;
- documentação;
- ADRs;
- CI.

## 8. UX e ecrãs

1. **Login:** autenticação Owner.
2. **Command Center:** resumo, alertas, tarefas e custos.
3. **CEO Chat:** objetivo, contexto, plano e execução.
4. **Organization:** organograma e departamentos.
5. **Agent Directory:** pesquisa, filtros e detalhe.
6. **Task Board:** lista, estado, prioridade e dependências.
7. **Task Detail:** plano, eventos, artefactos, custo e resultado.
8. **Approval Inbox:** aprovar/rejeitar com payload integral.
9. **Activity Feed:** linha temporal auditável.
10. **Knowledge & Documents:** documentos e fontes.
11. **Integrations:** estado e configuração.
12. **Settings & Budgets:** quotas, limites e políticas.
13. **Reports:** relatório diário/semanal e exportação.

### Direção visual
- interface premium, profissional e sóbria;
- tema escuro e claro;
- navegação lateral;
- cartões compactos;
- visualização de departamentos;
- estados por cor com acessibilidade;
- evitar animações que escondam estado real;
- mostrar sempre quando um agente está a pensar, executar, bloqueado ou aguarda aprovação.

## 9. Fluxos principais

### Fluxo A — objetivo empresarial
1. Owner escreve objetivo.
2. API valida sessão e tenant.
3. Orquestrador classifica intenção.
4. Se faltar informação, pergunta.
5. Produz plano JSON.
6. Policy engine avalia risco e orçamento.
7. UI apresenta plano para confirmação quando necessário.
8. Tarefas são criadas e colocadas na fila.
9. Agentes executam.
10. Resultados são verificados e agregados.
11. Owner recebe relatório e aprova ações pendentes.

### Fluxo B — lead recebida
1. Lead é criada por input manual ou integração autorizada.
2. Validação e deduplicação.
3. Agente de intake normaliza.
4. Agente de qualificação propõe classificação.
5. CRM recebe rascunho/atualização permitida.
6. Mensagem de contacto é preparada.
7. Owner aprova envio.
8. Resultado é registado.

### Fluxo C — análise imobiliária
1. Owner regista oportunidade.
2. Sistema valida campos obrigatórios.
3. Agente extrai e organiza dados.
4. Serviço determinístico calcula aquisição, impostos/custos configurados, obra, financiamento, venda e margem.
5. Agente explica pressupostos e riscos.
6. Owner recebe relatório.
7. Não existe oferta, compra ou compromisso automático.

### Fluxo D — aprovação de comunicação
1. Agente prepara mensagem.
2. Backend cria approval request com payload imutável e hash.
3. Owner revê destinatário e conteúdo.
4. Owner aprova ou rejeita.
5. Backend confirma que payload/hash não mudou.
6. Adapter envia.
7. Resultado real do fornecedor é registado.

## 10. Regras de negócio e autonomia

| Nível | Permitido |
|---|---|
| A0 | Ler dados autorizados |
| A1 | Preparar drafts, análises e alterações internas reversíveis |
| A2 | Ações externas apenas após aprovação |
| A3 | Alto impacto: aprovação explícita reforçada e validação profissional |

A autonomia é definida por ferramenta, agente, organização e contexto. Nunca é inferida pelo modelo.

## 11. Requisitos específicos Capital Ágil

### CRM e leads
Campos mínimos configuráveis:
- nome/identificador;
- canal de origem;
- serviço de interesse;
- estado;
- responsável;
- consentimento/base de licitude quando aplicável;
- próximo passo;
- data de contacto;
- notas minimizadas.

### Imobiliário
Campos:
- endereço/identificador do imóvel;
- tipologia e área;
- preço pedido;
- preço de aquisição previsto;
- impostos e custos estimados;
- orçamento de obra;
- contingência;
- prazo;
- custos de financiamento;
- preço de venda estimado;
- custos de venda;
- margem e ROI;
- fontes e pressupostos.

Cálculos devem estar em código testado, não depender de aritmética livre do LLM.

### Crédito
O MVP pode preparar estrutura de dados e calculadoras indicativas, mas só avançar para processos reais depois de:
- fórmulas e pressupostos validados;
- revisão do responsável pela atividade;
- definição de consentimentos e retenção;
- validação das regras aplicáveis;
- revisão de segurança dos documentos.

## 12. Analytics

Dashboard:
- tarefas concluídas/falhadas;
- tempo médio por tipo;
- custo IA por tarefa;
- taxa de aprovação/rejeição;
- leads por estado;
- tempo de resposta;
- oportunidades analisadas;
- horas poupadas estimadas e método de cálculo.

Não apresentar “receita gerada por IA” sem atribuição verificável. Distinguir estimativa, correlação e receita efetivamente recebida.

## 13. Plano de testes

- unit tests de serviços e cálculos;
- integration tests API/DB/queue;
- end-to-end UI;
- tenant isolation tests;
- permission tests;
- prompt injection tests;
- tool abuse tests;
- idempotency tests;
- retry/dead-letter tests;
- cost limit tests;
- approval tampering tests;
- backup/restore test;
- accessibility tests.

### Critérios de lançamento MVP
- todos os P0 concluídos;
- fluxos A e D aprovados;
- nenhuma vulnerabilidade crítica/alta por resolver;
- isolamento de tenant testado;
- aprovação obrigatória testada;
- custos e limites visíveis;
- backups testados;
- runbook de incidentes;
- Owner valida 10 tarefas reais não sensíveis.

## 14. Plano de implementação em 24 semanas

| Fase | Semanas | Resultado |
|---|---:|---|
| Descoberta e arquitetura | 1–3 | Repositório, ADR, auth, schema base |
| Core e agentes | 4–6 | Registry, tasks, orchestrator |
| Command Center | 7–10 | Dashboard, chat, task board, approvals |
| Fluxos piloto | 11–14 | Leads, imobiliário, drafts |
| Integrações e observabilidade | 15–18 | Adapters, métricas, alertas |
| Validação | 19–21 | QA, segurança, medição |
| Preparação SaaS | 22–24 | tenant onboarding e billing design |

## 15. Orçamento de referência

| Pacote | Estimativa |
|---|---:|
| Descoberta, arquitetura e UX | €3.000 |
| Backend, identidade e dados | €6.000 |
| Orquestração e agentes | €8.000 |
| Frontend | €5.000 |
| Integrações | €5.000 |
| Segurança e testes | €3.000 |
| Documentação e preparação SaaS | €3.000 |
| **Total** | **€33.000** |

O orçamento deve ser gerido por marcos e entregáveis. Qualquer alteração de âmbito que afete custo/prazo requer aprovação do Owner.

## 16. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Custos de IA imprevisíveis | quotas, budgets, routing e alertas |
| Alucinações | schemas, evidência, validação determinística |
| Ação externa indevida | policy engine e approvals |
| Fuga de dados entre tenants | RLS e testes adversariais |
| Prompt injection | isolamento de conteúdo e tool allowlist |
| Dependência de fornecedor | model gateway e adapters |
| Escopo demasiado amplo | P0/P1/P2 e releases |
| Integrações indisponíveis | estado explícito e retries |
| ROI não demonstrado | baseline e métricas antes/depois |
| Risco regulatório | revisão jurídica e profissional |

## 17. Decisões em aberto que não bloqueiam o scaffold

Claude Code deve criar interfaces/adapters e marcar como `TBD`, sem inventar:
- fornecedor CRM;
- fornecedor de email;
- fornecedor WhatsApp Business;
- cloud final;
- modelo de IA primário;
- política final de retenção;
- identidade visual final;
- plano de billing;
- ferramentas de contabilidade.

## 18. Primeiro sprint — instruções executáveis

1. Inspecionar repositório e ambiente.
2. Criar monorepo com Next.js, FastAPI e Docker Compose.
3. Criar `.env.example` sem valores secretos.
4. Criar PostgreSQL schema inicial e migrations.
5. Implementar autenticação e organização piloto.
6. Criar health checks.
7. Criar CI com lint, typecheck e testes.
8. Criar Command Center com estados vazios reais.
9. Criar README com comandos locais.
10. Apresentar relatório do sprint e riscos.

Não implementar agentes autónomos antes de concluir autenticação, tenant isolation, auditoria e tool policy engine.
