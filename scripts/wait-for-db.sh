#!/usr/bin/bash
set -euo pipefail
until pg_isready -h "$DB_HOST" -p "$DB_PORT" -d "$DB_NAME" -U "$DB_USER"; do
  echo "Waiting for Postgres..."; sleep 1;
done