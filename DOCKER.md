# Run this repo locally with Docker

This project is Odoo 19.0 (rebranded as Bobocorp in the Docker stack). A ready-to-use Docker Compose stack is provided for local development.

## Prerequisites

- Docker Desktop 4.x+
- docker compose v2

## Quick start

1. Build the image and start services:

```bash
cd docker
docker compose up --build
```

2. Open http://localhost:8069 and follow the Odoo database creation wizard. Use the Postgres credentials below.

## Services

- db: PostgreSQL 15 (exposed on 5432)
- bobocorp: Odoo 19 running your workspace code (exposed on 8069, longpolling on 8072)

## Default credentials

- POSTGRES_DB: postgres
- POSTGRES_USER: odoo
- POSTGRES_PASSWORD: odoo

These can be overridden via a `.env` file placed next to `docker-compose.yml`.

## Dev tips

- Code is bind-mounted from the repository root into `/workspace` inside the container. Any local edits are reflected immediately.
- Add custom addons in `addons/` and include them in `addons_path` (already set to `/workspace/addons`).
- Logs appear in the bobocorp container output. Adjust `LOG_LEVEL` in `.env`.

## Common overrides (.env)

Create `docker/.env` with:

```
POSTGRES_DB=postgres
POSTGRES_USER=odoo
POSTGRES_PASSWORD=odoo
HOST=0.0.0.0
PORT=8069
WORKERS=0
LOG_LEVEL=debug
```

## Useful commands

- Rebuild after dependency changes:

```bash
cd docker
docker compose build --no-cache bobocorp
```

- Open a shell in the Bobocorp container:

```bash
cd docker
docker compose exec bobocorp bash
```

- Run Odoo CLI help:

```bash
cd docker
docker compose exec bobocorp python ./odoo-bin --help
```

## Notes

- Python version is 3.12 as supported by this repo (see `odoo/release.py`).
- Postgres minimum required is 13; we use 15 by default.
- If you need external Python packages, add them to `requirements.txt` and rebuild the `bobocorp` image.
