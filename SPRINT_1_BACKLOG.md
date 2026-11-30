# Sprint 1 — Foundation & Core Infrastructure

**Estado:** Sprint em execução; backlog derivado da baseline.  
**Prioridade:** P0 salvo indicação em contrário.  
**Âmbito:** EPICs 01–07, conforme as fases solicitadas pelo Owner.  
**Fontes:** `MASTER_ARCHITECTURE.md`, `AGENT_BIBLE_200.md`, `PRD.md` e instruções do Sprint 1.

## Regras de âmbito

- Owner-only: não existe registo público. Não criar nem publicar credenciais iniciais.
- Preparar multi-tenancy desde o início; o tenant é identificado e validado no backend.
- Todas as entidades empresariais têm `organization_id`; catálogos globais versionados são a exceção.
- RLS e auditoria devem ser implementados e testados antes de qualquer capacidade de execução.
- Os 200 agentes são apenas registos de catálogo inativos. Não executar agentes, workers de agentes ou ferramentas externas.
- Não usar dados fictícios no dashboard de produção. Dados ainda indisponíveis devem aparecer como estados vazios ou indisponíveis explícitos.
- Mudanças de esquema requerem migrations versionadas e não destrutivas.
- Não declarar uma tarefa concluída sem os testes de aceitação correspondentes.

## Bloqueios e decisões do Owner

1. **Fornecedor de identidade e MFA — BLOQUEADO para EPIC 02:** escolher Supabase Auth ou um fornecedor OIDC compatível, conforme a arquitetura. Definir também como o MFA do Owner será ativado.
2. **Provisionamento inicial — BLOQUEADO para onboarding do Owner:** definir o processo seguro para criar a primeira organização e conta Owner, sem registo público e sem credenciais predefinidas.
3. **CI — RESOLVIDO:** o Owner escolheu GitHub Actions. A execução remota depende de configurar um repositório remoto e fazer push.
4. **Âmbito P0 do PRD:** o PRD descreve tarefas, planeamento, aprovações, quotas e execução como P0 do MVP. Para este sprint, prevalecem as instruções explícitas: essas capacidades de execução ficam fora do âmbito; somente a infraestrutura necessária e o catálogo/API/UI definidos abaixo são incluídos.

## Dependências entre EPICs

```text
EPIC 01 → EPIC 02 → EPIC 03 → EPIC 04 → EPIC 06 → EPIC 07
                                  └──────→ EPIC 05 → EPIC 06
```

EPIC 04 é uma barreira de segurança: nenhum fluxo de execução pode ser disponibilizado antes da aprovação dos testes de isolamento e auditoria.

## Progresso

- **S1-01.1 — CONCLUÍDA:** scaffolds Next.js/FastAPI, manifests e lockfiles; lint, typecheck, build e teste de health verificados.
- **S1-01.2 — IMPLEMENTADA/PENDENTE VALIDAÇÃO DE CONTAINERS:** configuração obrigatória, readiness real da API, migrations Alembic e Compose foram preparados; Docker não está disponível para validar builds e execução.
- **S1-01.3 — CONFIGURADA/PENDENTE EXECUÇÃO REMOTA:** workflow GitHub Actions inclui lint, typecheck, testes, build e validação offline de migrations; não foi fornecido remote GitHub.

## EPIC 01 — Fundação do projeto

### S1-01.1 — Estruturar o monorepo — CONCLUÍDA
- Criar a estrutura para `apps/web` (Next.js/TypeScript), `apps/api` (FastAPI), infraestrutura, migrations e documentação.
- Fixar dependências e gerar lockfiles para os package managers adotados.
- **Aceitação:** a estrutura permite instalar, executar lint/typecheck/testes e iniciar os serviços sem depender de ficheiros fora do repositório.

### S1-01.2 — Serviços locais e configuração
- Criar Docker Compose para web, API e PostgreSQL, com health checks e configuração por ambiente.
- Criar `.env.example` sem valores secretos; validar variáveis obrigatórias e falhar explicitamente quando faltarem.
- **Aceitação:** serviços iniciam com configuração documentada; nenhum segredo está no repositório ou frontend; health checks refletem a saúde real dos serviços.

### S1-01.3 — Documentação e CI
- Documentar pré-requisitos, instalação, execução, testes e recuperação local.
- Implementar CI para lint, typecheck, testes e validações de migrations depois da decisão sobre o fornecedor.
- **Aceitação:** comandos documentados são reproduzíveis; a CI falha quando qualquer verificação obrigatória falha.

## EPIC 02 — Autenticação exclusiva do Owner

### S1-02.1 — Autenticar o Owner
- Integrar o fornecedor aprovado; não criar credenciais, contas ou integração fictícias.
- Bloquear acesso não autenticado a todas as rotas protegidas.
- **Aceitação:** pedidos sem sessão válida são recusados; nenhuma rota de registo público existe; tentativas falhadas são limitadas e auditadas.

### S1-02.2 — Sessões e MFA
- Implementar sessões seguras, revogáveis e com expiração; habilitar MFA para o Owner.
- **Aceitação:** logout/revogação invalida a sessão; sessões expiradas são recusadas; MFA é exigido conforme a decisão aprovada; cookies e tokens não são expostos ao frontend/logs.

## EPIC 03 — Organização e contexto de tenant

### S1-03.1 — Modelo de organização e membership
- Criar migrations para organização, utilizador e membership/role, com identificadores e timestamps adequados.
- Provisionar a organização piloto apenas pelo processo aprovado; não criar registos fictícios em produção.
- **Aceitação:** utilizador Owner autenticado obtém a organização através da membership; não existe endpoint público para criar organizações ou memberships.

### S1-03.2 — Resolver e validar tenant no backend
- Derivar o tenant da sessão e membership autenticadas, nunca confiar num `organization_id` enviado pelo cliente.
- **Aceitação:** tenant ausente, inválido ou sem membership é recusado; alterar o tenant no payload não permite consultar ou alterar dados de outra organização.

## EPIC 04 — RLS e Audit Service

### S1-04.1 — Row Level Security
- Aplicar políticas RLS às tabelas tenant-scoped e configurar a aplicação para usar uma role sem privilégios de bypass.
- **Aceitação:** testes de integração com duas organizações isoladas demonstram negação de leitura e escrita cruzadas, inclusive em consultas diretas usando a role da aplicação.

### S1-04.2 — Auditoria append-only
- Criar migration e serviço para eventos de auditoria tenant-scoped, com ator, ação, recurso, timestamp e metadados redigidos.
- Expor leitura autorizada; impedir alterações e eliminações pela API normal e pela role de aplicação.
- **Aceitação:** eventos persistidos podem ser consultados conforme o tenant; operações de update/delete são recusadas; passwords, tokens e segredos não aparecem nos eventos.

### S1-04.3 — Testar a barreira antes de execução
- Executar testes de autenticação, autorização, RLS e auditoria antes de habilitar qualquer funcionalidade que execute trabalho.
- **Aceitação:** qualquer falha nestes controlos bloqueia o release; não há endpoints ou workers de execução de agentes.

## EPIC 05 — Agent Registry

### S1-05.1 — Catálogo versionado dos 200 agentes
- Importar as definições do `AGENT_BIBLE_200.md` como catálogo global, com chave estável, nome, departamento e descrição disponíveis na baseline.
- Criar migration/seed reexecutável sem duplicar registos; todos começam inativos.
- **Aceitação:** testes verificam 200 chaves únicas correspondentes à baseline e estado inativo; não existem prompts secretos, credenciais, ferramentas executáveis ou agentes ativos.

## EPIC 06 — API versionada e middleware

### S1-06.1 — API v1, autenticação e tenant middleware
- Implementar prefixo `/api/v1`, middleware de sessão/autorização e resolução de tenant.
- Documentar endpoints e schemas reais em OpenAPI.
- **Aceitação:** endpoints protegidos aplicam os controlos de EPIC 02–04; respostas de erro seguem formato seguro com código, mensagem e request ID.

### S1-06.2 — Endpoints de leitura do core
- Implementar apenas endpoints de saúde, identidade/organização, catálogo de agentes e atividade de auditoria necessários à interface.
- **Aceitação:** resultados vêm de serviços e persistência reais; filtros tenant-scoped são aplicados no backend; auditoria não tem endpoints normais de escrita/alteração/remoção.

## EPIC 07 — Command Center

### S1-07.1 — Login e navegação protegida
- Implementar login Owner e navegação para Dashboard, Agent Directory, Audit & Activity, Organization e Settings.
- **Aceitação:** utilizador não autenticado não vê dados protegidos; logout encerra o acesso.

### S1-07.2 — Vistas alimentadas por serviços reais
- Implementar as vistas do catálogo, organização e atividade usando a API v1.
- Apresentar estados vazios, indisponíveis e erros sem substituir respostas por dados demonstrativos.
- **Aceitação:** dados apresentados correspondem a respostas persistidas; erros são visíveis; nenhuma métrica fictícia é apresentada como real.

### S1-07.3 — Dashboard
- Apresentar somente indicadores que tenham fonte de dados real nesta fase e indicar período/origem.
- **Aceitação:** na ausência de dados, mostrar estado vazio ou indisponível; não inventar tarefas, custos, aprovações, leads ou resultados.

## Validação do Sprint

- Unitários e integração para serviços, migrations e API.
- Autenticação: sessão ausente, inválida, expirada, revogada, MFA e limitação de tentativas.
- Autorização: Owner-only e acesso às rotas protegidas.
- Isolamento multi-tenant e RLS com pelo menos duas organizações de teste isoladas, apenas no ambiente de testes.
- Auditoria: criação, leitura tenant-scoped, redação e rejeição de update/delete pela API normal.
- Catálogo: 200 registos, chaves únicas e todos inativos.
- E2E: login, navegação e vistas com dados reais/estados vazios.
- Recuperação: documentar e testar backup/restauro da base de dados local sem usar dados de produção.
- Reexecutar as suites após corrigir falhas; reportar todos os resultados, incluindo testes falhados ou ignorados.

## Definition of Done do Sprint

- Todos os critérios P0 deste backlog passam.
- Nenhum bloqueio de segurança permanece aberto.
- RLS, autenticação e auditoria foram testadas antes de disponibilizar as vistas protegidas.
- Migrations são versionadas e não destrutivas; CI, testes e documentação estão atualizados.
- Não existem segredos no repositório, registo público, dados fictícios apresentados como reais, integrações inventadas ou execução de agentes.
- Relatório final enumera tarefas, ficheiros, decisões, testes/resultados, problemas, riscos, custos/dependências e estado de cada requisito.

**Fora do Sprint 1:** execução/autonomia de agentes, workers, orquestração de tarefas, ferramentas externas, integrações de negócio e qualquer funcionalidade de execução que dependa de aprovações ou políticas ainda não implementadas.
