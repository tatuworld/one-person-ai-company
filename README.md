# ONE-PERSON AI COMPANY

Base monorepo do piloto Capital Ágil. Esta fase entrega apenas a fundação
Next.js/FastAPI/PostgreSQL. Não implementa autenticação, agentes ou execução
de tarefas.

## Pré-requisitos no Windows

- Windows 10/11 com PowerShell.
- Node.js 20.9 ou superior e npm 11.
- Python 3.12–3.15 e uv 0.13.10 (`python -m pip install --user uv==0.13.10`).
- Docker Desktop com Docker Compose para executar a stack completa. O PostgreSQL
  fica local, publicado apenas em `127.0.0.1:5432`. Também é possível usar uma
  instalação nativa de PostgreSQL 18 para executar API e frontend fora do Docker.

## Arranque da stack local

Na raiz do repositório, copie a configuração de exemplo, substitua a password
local de exemplo e confirme que o Docker Desktop está em execução:

```powershell
Copy-Item .env.example .env
notepad .env
docker compose config
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://localhost:8000/health
```

O healthcheck da API só responde `{"status":"ok"}` quando consegue consultar o
PostgreSQL. Se a BD estiver indisponível, responde HTTP 503. O Compose aguarda
que o healthcheck da BD passe antes de iniciar a API.

Parar os serviços sem apagar a BD:

```powershell
docker compose down
```

Os dados ficam num volume nomeado. `docker compose down --volumes` apaga esse
volume e todos os dados locais; use apenas se quiser reiniciar a BD do zero.

## Execução local sem containers

Com PostgreSQL 18 instalado e em execução no Windows, configure no `.env` o
utilizador, password, base de dados e porta desse servidor. Depois, na raiz:

```powershell
npm ci
python -m uv sync --project apps/api --group dev
```

Inicie o frontend e a API em terminais PowerShell separados, ambos na raiz:

Terminal 1:

```powershell
npm run dev:web
```

Terminal 2:

```powershell
python -m uv run --project apps/api uvicorn app.main:app --app-dir apps/api --reload
```

O frontend usa `NEXT_PUBLIC_API_BASE_URL` (por omissão `http://localhost:8000`)
para formar URLs para a API. Na execução direta, defina essa variável no
ambiente PowerShell se usar uma porta diferente. A API lê as variáveis
PostgreSQL do `.env` na raiz; valores obrigatórios em falta ou vazios impedem
o arranque.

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
offline das migrations e build web. Não foi configurado um remote GitHub porque
nenhum URL de repositório foi fornecido; adicione-o localmente antes de fazer
push para executar o workflow remotamente.
