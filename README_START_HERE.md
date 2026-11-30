# ONE-PERSON AI COMPANY — pacote técnico inicial

Ficheiros:
- `MASTER_ARCHITECTURE.md` — arquitetura, stack, domínios, segurança, APIs e deployment.
- `AGENT_BIBLE_200.md` — catálogo dos 200 perfis de agentes e regras transversais.
- `PRD.md` — requisitos funcionais/não funcionais, fluxos, UX, aceitação e plano de implementação.

## Como iniciar no Claude Code
1. Criar um repositório Git vazio.
2. Copiar estes três ficheiros para `docs/`.
3. Abrir o repositório no Claude Code.
4. Enviar o prompt:

Lê integralmente `docs/MASTER_ARCHITECTURE.md`, `docs/AGENT_BIBLE_200.md` e `docs/PRD.md`.
Trata-os como baseline do projeto. Primeiro inspeciona o repositório e o ambiente; depois apresenta um plano de execução para o Sprint 0/1, os riscos e os ficheiros que vais criar. Não comeces por implementar funcionalidades fora do primeiro sprint. Não inventes credenciais, integrações nem resultados. Implementa autenticação, isolamento multi-tenant, auditoria e políticas antes de permitir execução de ferramentas externas. Trabalha em pequenas entregas testáveis e termina cada etapa com testes, documentação e resumo de alterações.

## Nota
Os documentos definem uma baseline técnica. Antes de produção, confirmar versões de dependências, custos reais, requisitos legais, segurança, contratos de fornecedores e âmbito final.
