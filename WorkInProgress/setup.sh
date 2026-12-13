#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
set -a; source .env; set +a
psql "$PG_ADMIN_URL" -v ON_ERROR_STOP=1 -f postgres/01-schema.sql
psql "$PG_ADMIN_URL" -v ON_ERROR_STOP=1 -f postgres/02-seed.sql | tee evidencias/seed.txt
psql "$PG_ADMIN_URL" -v ON_ERROR_STOP=1 -v cdc_password="$PG_CDC_PASSWORD" -f postgres/03-cdc-user.sql
python3 scripts/schema_test.py | tee evidencias/schema.txt
python3 scripts/render_connector.py
printf '%s\n' 'Prossiga com docs/cloud.md para provisionar o conector e Flink.'
