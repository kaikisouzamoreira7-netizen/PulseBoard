# PulseBoard

Dashboard de inteligência para projetos GitHub. O projeto sincroniza repositórios públicos de um usuário, persiste os dados em PostgreSQL e apresenta métricas e um score de saúde no React.

## Requisitos
- Docker Desktop
- Git

## Rodar
Na pasta do projeto:

```powershell
docker compose up --build -d
docker compose ps
```

Abra:
- Frontend: http://localhost:5173
- API: http://localhost:8000/docs
- Health: http://localhost:8000/api/health

Digite um usuário do GitHub no dashboard e clique em **Sincronizar**.

## GitHub Token opcional
A API pública do GitHub funciona sem token, mas tem limite de requisições. Para uso mais frequente, crie um arquivo `.env` na raiz:

```env
GITHUB_TOKEN=seu_token
```

Nunca publique esse arquivo no GitHub.

## Comandos úteis

```powershell
docker compose logs backend --tail=50
docker compose logs frontend --tail=50
docker compose down
```

Para resetar o banco de demonstração localmente:

```powershell
docker compose down -v
docker compose up --build -d
```
