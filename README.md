# ONE-PERSON AI COMPANY

Base monorepo do piloto Capital Ágil. A Fase 2 entrega apenas a fundação
Next.js/FastAPI/PostgreSQL. Não implementa autenticação, agentes ou execução
de tarefas.

## Pré-requisitos no Windows

- Windows 10/11 com PowerShell.
- Node.js 20.9 ou superior e npm 11.
- Python 3.12–3.15 e uv 0.13.10 (`python -m pip install --user uv==0.13.10`).
- PostgreSQL local instalado, serviço ativo e base de dados/utilizador criados.

Por decisão do Owner, não executar Docker Compose localmente no Windows para
reduzir o uso de RAM. `docker-compose.yml` mantém-se como artefacto de
arquitetura; a validação local usa PostgreSQL nativo.

## Configuração e arranque local

Crie o `.env` na raiz do repositório, mantendo-o fora do Git. A API aceita
`DATABASE_URL` (URL PostgreSQL) ou o conjunto `POSTGRES_DB`, `POSTGRES_USER`,
`POSTGRES_PASSWORD`, com `POSTGRES_HOST` e `POSTGRES_PORT` opcionais. Não
imprima nem coloque credenciais no frontend.

Se ainda não tiver um `.env`, comece pela configuração de exemplo e substitua
os valores pelo acesso à sua BD local:

```powershell
Copy-Item .env.example .env
notepad .env
npm ci
python -m uv sync --project apps/api --group dev
```

Inicie a API e o frontend em terminais PowerShell separados, ambos na raiz:

Terminal 1:

```powershell
python -m uv run --project apps/api uvicorn app.main:app --app-dir apps/api --reload
```

Terminal 2:

```powershell
npm run dev:web
```

Valide a API:

```powershell
Invoke-RestMethod http://localhost:8000/health
```

O endpoint devolve `{"status":"ok"}` apenas quando consegue consultar o
PostgreSQL; se a BD estiver indisponível, devolve HTTP 503. O frontend usa
`NEXT_PUBLIC_API_BASE_URL` (por omissão `http://localhost:8000`) para formar
URLs da API.

## Validação, testes e migrations

```powershell
npm run lint:web
npm run typecheck:web
npm run build:web
npm run lint:api
npm run typecheck:api
npm run test:api
python -m uv run --project apps/api alembic -c apps/api/alembic.ini upgrade head --sql
```

As migrations Alembic vivem em `infra/migrations/versions`. Ainda não existe
schema de negócio nesta fase. Para aplicar migrations futuras à BD local, use
`python -m uv run --project apps/api alembic -c apps/api/alembic.ini upgrade head`.

O workflow `.github/workflows/ci.yml` executa lint, typecheck, testes, validação
offline das migrations e build web em pushes e pull requests. O repositório
está ligado ao remote GitHub `origin`; a CI da Fase 2 passou.
