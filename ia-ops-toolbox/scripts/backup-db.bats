# Jour 2 - TP 2.2 | enonce : cours/jour2/05-tp02-refactor-script-legacy.md | corrige source : cours/jour2/corriges/corrige-05-tp02-refactor-script-legacy.md

#!/usr/bin/env bats
# Non-regression tests for backup-db.sh

teardown() {
  rm -f backup-*.sql
}

@test "echec si argument manquant" {
  run ./scripts/backup-db.sh
  [ "$status" -ne 0 ]
}

@test "echec si base hors liste SemiShop" {
  run ./scripts/backup-db.sh foo_db
  [ "$status" -ne 0 ]
  # no partial file must be left behind
  run bash -c 'ls backup-foo_db-*.sql'
  [ "$status" -ne 0 ]
}

@test "dump nominal d'une base valide" {
  docker inspect semishop-postgres > /dev/null 2>&1 || skip "stack SemiShop arretee"
  run ./scripts/backup-db.sh inventory_db
  [ "$status" -eq 0 ]
  run bash -c 'grep -q "PostgreSQL database dump" backup-inventory_db-*.sql'
  [ "$status" -eq 0 ]
}
