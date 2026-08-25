# Jour 2 - TP 2.2 | enonce : cours/jour2/05-tp02-refactor-script-legacy.md | corrige source : cours/jour2/corriges/corrige-05-tp02-refactor-script-legacy.md

#!/usr/bin/env bash
# backup-db.sh - dump one SemiShop database into a dated SQL file (hardened)
set -euo pipefail
IFS=$'\n\t'

# Verify the argument is present (errors out with a message if not)
db="${1:?usage: backup-db.sh <db>}"

# Whitelist: the six SemiShop logical databases
# (created by infra/postgres/init/01-init.sql in the lab)
valid_dbs="referentiel_db metier_db cart_db inventory_db customer_db payment_db"
if ! echo "$valid_dbs" | tr ' ' '\n' | grep -qx "$db"; then
  echo "error: unknown SemiShop database: $db" >&2
  echo "valid databases: $valid_dbs" >&2
  exit 1
fi

# Verify the postgres container is running (fixed name from the compose file)
if ! docker inspect --format '{{.State.Running}}' semishop-postgres 2>/dev/null | grep -qx true; then
  echo "error: container semishop-postgres is not running (start the lab: make up)" >&2
  exit 1
fi

archive="backup-${db}-$(date +%F).sql"

# Dump; on failure remove the partial file and fail loudly.
# The redirection creates the file BEFORE pg_dump can fail: without the
# cleanup, a failed dump leaves an empty .sql behind.
if ! docker exec semishop-postgres pg_dump -U semishop "$db" > "$archive"; then
  rm -f "$archive"
  echo "error: pg_dump failed for $db" >&2
  exit 1
fi

echo "backup done: $archive"
