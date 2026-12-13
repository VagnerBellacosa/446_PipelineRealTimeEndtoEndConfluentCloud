#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
cat docs/teardown.md
# A remoção de recursos exige confirmação explícita no console; não apaga ambientes automaticamente.
rm -f connectors/cdc.local.json
