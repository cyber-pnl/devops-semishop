<!-- Jour 2 - TP 2.2 | enonce : cours/jour2/05-tp02-refactor-script-legacy.md -->

# Note de revue - refactoring backup-db.sh
## Corrige par l'IA
set -euo pipefail, ${1:?usage}, liste blanche des six bases, verification
du conteneur, messages sur stderr + codes non nuls.
## Manque par l'IA (ajoute a la main)
- Suppression du dump partiel quand pg_dump echoue : la redirection cree
  le fichier avant l'echec, l'IA ne l'avait pas vu.
## Sur-genere par l'IA (retire)
- Compression gzip et rotation des dumps, non demandees.
## Non-regression
bats : 3 tests, 0 failures. shellcheck : propre.
## Lecon -> candidat rule
L'IA ne controle pas les codes de sortie des commandes redirigees et laisse
des artefacts partiels -> rule rules/bash-strict.md (set -euo pipefail +
verification des codes de sortie + aucun artefact partiel en cas d'echec).
