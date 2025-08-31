#!/usr/bin/bash
set -euo pipefail
source ./.env || true
./scripts/wait-for-db.sh
alembic upgrade head