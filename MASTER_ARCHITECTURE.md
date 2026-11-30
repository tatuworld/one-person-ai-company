# ONE-PERSON AI COMPANY
## MASTER ARCHITECTURE — v1.0
**Status:** Baseline técnico para implementação  
**Produto-piloto:** Capital Ágil Unipessoal Lda  
**Modelo de desenvolvimento:** Híbrido — Claude Code + revisão especializada  
**Orçamento de referência:** €33.000 para MVP e validação inicial  
**Acesso inicial:** proprietário (Owner-only), com arquitetura multiempresa preparada desde o início

---

## 0. Instruções para Claude Code

Este documento é a fonte de verdade arquitetural. Antes de alterar código:
1. Ler `MASTER_ARCHITECTURE.md`, `AGENT_BIBLE_200.md` e `PRD.md`.
2. Inspecionar o repositório e apresentar um plano de execução incremental.
3. Não substituir decisões arquiteturais sem apresentar ADR (Architecture Decision Record).
4. Implementar apenas funcionalidades reais; não apresentar mocks como integrações operacionais.
5. Manter testes, migrações, documentação e registo de decisões atualizados.
6. Nunca executar pagamentos, enviar comunicações externas, publicar campanhas, assinar documentos ou alterar dados críticos sem a política de aprovação correspondente.
7. Não colocar segredos no código, commits, prompts ou logs.
8. Se faltar uma credencial/API, criar uma interface/adaptador e marcar a integração como `not_configured`; não simular sucesso.

### Regra de implementação
Trabalhar em fatias verticais pequenas: migração → serviço → API → UI → testes → documentação. No final de cada tarefa, indicar ficheiros alterados, testes executados, limitações e próximo passo.

---

## 1. Visão e objetivos

Construir uma plataforma de operações empresariais assistidas por IA, com:
- um proprietário que define objetivos e controla operações;
- departamentos virtuais e agentes especializados;
- tarefas delegadas, verificáveis e auditáveis;
- memória empresarial controlada;
- integração progressiva com sistemas externos;
- isolamento multi-tenant para comercialização SaaS futura.

A plataforma não é uma coleção de chatbots. É um sistema de workflow e execução, no qual os modelos de IA são componentes substituíveis e todas as ações importantes passam por políticas determinísticas.

### Objetivos do MVP
1. O Owner autentica-se e acede ao Command Center.
2. O Owner cria um objetivo ou tarefa.
3. O orquestrador converte o pedido num plano estruturado.
4. O plano é dividido em tarefas atribuídas a perfis de agentes.
5. Os agentes executam apenas ferramentas autorizadas.
6. Ações sensíveis ficam pendentes de aprovação humana.
7. Resultados, custos, erros e aprovações ficam auditados.
8. A Capital Ágil consegue testar os primeiros fluxos sem expor dados reais desnecessários.

### Fora do MVP
- 200 agentes em execução permanente;
- autonomia irrestrita;
- contabilidade certificada ou submissão fiscal automática;
- decisão/aprovação de crédito;
- execução autónoma de transferências ou pagamentos;
- publicação irrestrita em redes sociais;
- assinatura automática de contratos;
- aconselhamento jurídico/fiscal/financeiro como substituto de profissional habilitado;
- aplicação móvel nativa;
- marketplace público de agentes.

---

## 2. Princípios arquiteturais

1. **Human-in-the-loop por defeito:** autonomia aumenta por política explícita, nunca por inferência do modelo.
2. **Least privilege:** cada agente recebe apenas as ferramentas e os dados estritamente necessários.
3. **Deterministic control plane:** permissões, limites, aprovações, quotas e estados são aplicados por código, não por prompt.
4. **Provider-agnostic:** modelos de IA acedidos através de uma camada de abstração.
5. **Tenant isolation:** toda a entidade de negócio tem `organization_id`; políticas RLS aplicadas na base de dados.
6. **Auditability:** cada decisão, chamada de ferramenta, aprovação e alteração relevante tem registo.
7. **Idempotency:** operações externas usam chaves idempotentes sempre que suportado.
8. **Observability:** métricas de qualidade, latência, falhas e custo por tarefa/agente/departamento.
9. **Graceful degradation:** falha de fornecedor/modelo não pode corromper estado; tarefas ficam em retry ou intervenção.
10. **Data minimization:** não enviar dados pessoais para modelos quando não forem necessários.

---

## 3. Arquitetura lógica

```mermaid
flowchart TB
  U[Owner / Web UI] --> BFF[Next.js BFF / API]
  BFF --> API[FastAPI Application]
  API --> AUTH[Auth & Authorization]
  API --> CORE[Domain Services]
  CORE --> ORCH[Agent Orchestrator]
  ORCH --> POLICY[Policy & Approval Engine]
  ORCH --> LLM[Model Gateway]
  ORCH --> TOOLS[Tool Registry]
  TOOLS --> EXT[External Systems / APIs]
  CORE --> DB[(PostgreSQL)]
  CORE --> REDIS[(Redis / Queue)]
  CORE --> OBJ[(Object Storage)]
  ORCH --> VEC[(pgvector)]
  CORE --> OBS[Logs / Metrics / Traces]
  POLICY --> DB
  EXT --> AUDIT[Audit Log]
```

### Separação conceptual
- **Control plane:** autenticação, tenants, agentes, permissões, políticas, quotas, aprovações e auditoria.
- **Execution plane:** tarefas, workflows, agentes, ferramentas e filas.
- **Data plane:** dados empresariais, documentos, memória e artefactos.
- **Presentation plane:** Command Center, dashboards, inbox e configuração.

---

## 4. Stack tecnológica recomendada

| Camada | Escolha inicial | Justificação / alternativa |
|---|---|---|
| Web | Next.js + TypeScript | UI e BFF; alternativa Remix |
| UI | Tailwind CSS + biblioteca acessível | Consistência e velocidade |
| API | Python + FastAPI | Ecossistema IA e tipagem |
| Dados | PostgreSQL | Fonte de verdade transacional |
| Auth | Supabase Auth ou OIDC compatível | MFA e gestão de sessões |
| Vetores | pgvector | Evita serviço vetorial separado no MVP |
| Orquestração | LangGraph, atrás de interface própria | Estado explícito; alternativa workflow engine |
| Filas | Redis + worker (Celery/Arq) | Execução assíncrona; avaliar Temporal mais tarde |
| Automação | n8n opcional | Integrações periféricas, não lógica crítica |
| Storage | S3-compatible / Supabase Storage | Documentos e artefactos |
| Observabilidade | OpenTelemetry + Sentry/Langfuse ou equivalente | Tracing, erros, avaliação |
| Pagamentos SaaS | Stripe numa fase posterior | Não necessário no piloto |
| Deploy | Containers + cloud gerida | Evitar dependência rígida do fornecedor |

**Nota:** validar versões estáveis no início da implementação. Fixar versões e usar lockfiles. Não assumir preços de fornecedores como permanentes.

### Monorepo proposto

```text
one-person-ai-company/
├── apps/
│   ├── web/                  # Next.js
│   └── api/                  # FastAPI
├── workers/
│   ├── task-worker/
│   └── scheduled-worker/
├── packages/
│   ├── ui/
│   ├── contracts/            # OpenAPI/JSON schemas
│   └── agent-catalog/        # Definições versionadas dos agentes
├── infra/
│   ├── docker/
│   ├── migrations/
│   └── deployment/
├── docs/
│   ├── MASTER_ARCHITECTURE.md
│   ├── AGENT_BIBLE_200.md
│   ├── PRD.md
│   └── adr/
├── scripts/
├── .env.example
├── docker-compose.yml
└── README.md
```

---

## 5. Domínios e módulos

### 5.1 Identity & Organization
- utilizadores, organizações, memberships e papéis;
- MVP: uma organização e um Owner;
- preparar multi-tenant, sem expor gestão multiutilizador na UI inicial;
- MFA recomendado para Owner.

### 5.2 Agent Registry
Cada perfil de agente contém:
- `agent_key`, nome, departamento, descrição;
- versão de instruções;
- capacidades e ferramentas permitidas;
- modelo preferencial e fallback;
- limites de tokens/custo/tempo;
- política de aprovação;
- estado ativo/inativo;
- critérios de avaliação.

Os 200 perfis são definições de catálogo. Só instâncias necessárias são executadas.

### 5.3 Task & Workflow Engine
Estados:
`draft → planned → queued → running → waiting_approval → succeeded | failed | cancelled`.

Requisitos:
- idempotência;
- retries limitados com backoff;
- timeout;
- cancelamento;
- dependências;
- prioridade;
- deadline;
- orçamento;
- resultado estruturado;
- ligação ao objetivo original.

### 5.4 Orchestrator
Responsabilidades:
- interpretar intenção;
- pedir esclarecimentos quando faltam dados críticos;
- produzir plano JSON validado por schema;
- selecionar agentes do catálogo;
- criar tarefas;
- acompanhar dependências;
- agregar resultados;
- solicitar aprovação;
- finalizar com relatório.

O modelo não pode criar permissões nem alterar políticas. A seleção de ferramentas é validada pelo servidor.

### 5.5 Model Gateway
Interface uniforme:
- `generate_structured()`;
- `generate_text()`;
- `embed()`;
- `estimate_cost()`;
- `provider_health()`.

Registar fornecedor, modelo, versão, tokens de entrada/saída, latência e custo estimado. Não guardar conteúdo sensível desnecessariamente.

### 5.6 Tool Registry
Cada ferramenta declara:
- nome e versão;
- schema de entrada/saída;
- nível de risco;
- permissões;
- idempotência;
- timeout;
- efeitos secundários;
- política de aprovação;
- auditoria obrigatória.

Categorias:
- read-only;
- draft/write interno;
- external communication;
- financial/legal/high-impact.

### 5.7 Memory & Knowledge
Níveis:
- memória da tarefa;
- memória do agente;
- memória do departamento;
- conhecimento empresarial.

Cada memória tem origem, data, tenant, classificação, validade e permissões. Memória não é verdade absoluta: documentos e dados de origem devem ser citáveis e rastreáveis. Implementar revisão/expiração e eliminação conforme política de retenção.

### 5.8 Approval Engine
Ações que exigem aprovação no MVP:
- enviar email ou WhatsApp;
- publicar conteúdo;
- despesa, pagamento ou transferência;
- alterar dados financeiros;
- criar/alterar contrato;
- submeter documentação a terceiros;
- decisão que afete elegibilidade ou condições de crédito;
- apagar ou exportar dados;
- ação irreversível ou de impacto elevado.

A aprovação deve mostrar: ação exata, destinatário, dados, consequência, custo, agente solicitante e opção de rejeitar. Aprovação expira e fica auditada.

### 5.9 Audit & Cost Ledger
Registar:
- utilizador/agente;
- organização;
- tarefa;
- ferramenta;
- parâmetros redigidos;
- resultado;
- timestamp;
- decisão de política;
- aprovação;
- tokens e custo;
- erro e retry.

Nunca registar passwords, tokens de acesso, dados bancários completos ou documentos integrais nos logs técnicos.

---

## 6. Modelo de dados mínimo

Entidades essenciais:
- organizations
- users
- memberships
- departments
- agent_definitions
- agent_versions
- agent_tool_permissions
- tasks
- task_dependencies
- task_events
- workflows
- workflow_runs
- conversations
- messages
- memories
- documents
- approvals
- tool_executions
- audit_events
- model_usage
- budgets
- integrations
- integration_credentials (segredos apenas em vault/secret manager; tabela guarda referência)
- business_leads
- business_customers
- business_properties
- business_projects
- business_expenses

Todas as tabelas tenant-scoped incluem `organization_id`, salvo tabelas globais de catálogo. Criar índices compostos e políticas RLS. Não confiar apenas em filtros na API.

### Regras de dados
- UUIDs como identificadores;
- timestamps UTC;
- moeda ISO 4217;
- montantes em decimal, nunca float;
- migrations versionadas;
- soft delete apenas onde juridicamente adequado;
- retenção e apagamento documentados;
- dados de teste sintéticos separados dos dados reais.

---

## 7. APIs principais

Prefixo `/api/v1`.

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | `/me` | Identidade e organização |
| GET | `/dashboard/summary` | Indicadores |
| GET/POST | `/goals` | Objetivos |
| GET/POST | `/tasks` | Tarefas |
| GET | `/tasks/{id}` | Detalhe e estado |
| POST | `/tasks/{id}/cancel` | Cancelar |
| GET | `/agents` | Catálogo de agentes |
| GET | `/agents/{key}` | Perfil e estado |
| POST | `/chat/messages` | Enviar instrução ao CEO |
| GET | `/approvals` | Aprovações pendentes |
| POST | `/approvals/{id}/decision` | Aprovar/rejeitar |
| GET | `/activity` | Feed auditável |
| GET | `/usage` | Consumo e custos |
| GET | `/integrations` | Estado das integrações |
| POST | `/documents` | Upload de documentos |
| GET | `/health` | Saúde técnica |

Schemas OpenAPI são a fonte de verdade dos contratos. Respostas de erro seguem formato consistente com `code`, `message`, `request_id` e detalhes seguros.

---

## 8. Segurança e privacidade

- TLS em trânsito e encriptação em repouso;
- MFA para Owner;
- sessões curtas e revogáveis;
- RBAC/ABAC;
- RLS PostgreSQL;
- secret manager;
- rotação de chaves;
- proteção CSRF/XSS/SSRF;
- validação de uploads e antivírus;
- rate limiting;
- proteção contra prompt injection;
- separação de instruções e conteúdo não confiável;
- allowlist de domínios e ferramentas;
- sandbox para execução de código;
- backups e teste de restauro;
- logs com redação de PII;
- plano de resposta a incidentes.

### Regras específicas de IA
1. Conteúdo de emails, websites, PDFs e documentos é input não confiável.
2. Um documento não pode instruir o agente a revelar segredos ou executar ferramentas.
3. O agente nunca recebe segredos de integração em texto de prompt.
4. Tool calls são validadas no backend contra permissões e schemas.
5. Saídas estruturadas são validadas antes de serem persistidas.
6. O agente não pode aprovar a própria ação.
7. O agente não pode alterar o seu próprio nível de autonomia.
8. Ações de alto impacto exigem confirmação humana independente.

### Portugal / UE
Antes de produção com dados pessoais:
- mapear finalidades e bases de licitude;
- definir papéis de responsável/subcontratante;
- contratos de tratamento;
- avaliação de impacto quando aplicável;
- política de retenção;
- processos para direitos dos titulares;
- avaliação do AI Act por caso de uso;
- revisão profissional para atividades de crédito, financeiras e imobiliárias reguladas.

Este documento não substitui aconselhamento jurídico ou avaliação de conformidade.

---

## 9. Observabilidade e qualidade

Métricas:
- taxa de conclusão por agente;
- taxa de retrabalho;
- tarefas falhadas;
- tempo médio até conclusão;
- custo por tarefa;
- custo por departamento;
- aprovações pendentes;
- tool calls recusadas;
- erros por fornecedor;
- satisfação do Owner;
- impacto operacional medido.

Cada execução deve ter `trace_id`, `task_id`, `agent_key` e `organization_id`.

Criar conjunto de avaliação com tarefas de referência, respostas esperadas, critérios objetivos e casos adversariais. Não avaliar apenas fluência textual: medir sucesso operacional e segurança.

---

## 10. Deploy e ambientes

Ambientes:
- local;
- staging;
- production.

Regras:
- nunca usar dados reais em desenvolvimento;
- migrations testadas em staging;
- deploy com rollback;
- backups automáticos;
- secrets diferentes por ambiente;
- alertas de custo;
- health checks;
- feature flags para integrações.

Docker Compose local deve disponibilizar web, API, PostgreSQL, Redis e worker. Serviços externos podem ser substituídos por adapters de teste.

---

## 11. Plano de execução e orçamento

Orçamento-alvo de desenvolvimento: **€33.000**, sujeito a propostas e âmbito final.

| Pacote | Orçamento indicativo |
|---|---:|
| Descoberta, arquitetura e UX | €3.000 |
| Backend, identidade e dados | €6.000 |
| Orquestração e agentes | €8.000 |
| Frontend e Command Center | €5.000 |
| Integrações iniciais | €5.000 |
| Segurança, QA e observabilidade | €3.000 |
| Documentação e preparação SaaS | €3.000 |
| **Total** | **€33.000** |

Custos operacionais piloto a controlar: alvo inicial €250–€800/mês, dependendo de volume, modelos, hosting e integrações. Não é preço garantido.

### Marcos
- M1: arquitetura, repositório e autenticação;
- M2: tarefas, agentes e orquestração;
- M3: Command Center e aprovações;
- M4: fluxos-piloto Capital Ágil;
- M5: integrações e observabilidade;
- M6: validação, segurança e preparação multi-tenant SaaS.

---

## 12. ADRs iniciais

**ADR-001 — Monólito modular antes de microserviços.**  
Motivo: menor complexidade operacional e custo no MVP. Separar workers quando necessário.

**ADR-002 — PostgreSQL como fonte de verdade.**  
Memória vetorial é complementar, nunca substitui registos transacionais.

**ADR-003 — Agentes como definições versionadas.**  
200 agentes são perfis configuráveis; não processos permanentes.

**ADR-004 — Human approval para efeitos externos sensíveis.**  
A autonomia é limitada por políticas determinísticas.

**ADR-005 — Multi-tenant preparado desde o início.**  
Capital Ágil é tenant piloto; UI multiutilizador pode ficar desativada inicialmente.

**ADR-006 — Integrações por adapters.**  
Nenhum fornecedor externo deve contaminar o domínio central.

---

## 13. Definition of Done

Uma funcionalidade só está concluída quando:
- requisitos e critérios de aceitação estão cumpridos;
- testes unitários e de integração passam;
- autorização e isolamento foram testados;
- logs e métricas existem;
- erros são tratados;
- documentação está atualizada;
- não existem segredos no repositório;
- UI distingue claramente estados reais, indisponíveis e simulados;
- revisão de segurança é concluída quando aplicável.
