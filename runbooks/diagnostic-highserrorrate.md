<!-- Jour 7 - TP 7.2 | enonce : cours/jour7/05-tp72-alerte-anomalie-diagnostic.md | corrige source : cours/jour7/corriges/corrige-05-tp72-alerte-anomalie-diagnostic.md -->

# Diagnostic - HighErrorRate - 2026-08-15 14:09
## Hypothese
Panne d'une dependance aval (base de donnees inventory_db) : le processus inventory est
vivant (/health UP, conteneur healthy) mais chaque requete metier echoue a l'acces base.
Ce n'est ni un crash du service ni un probleme de deploiement recent.

## Preuve
sum(rate(http_server_request_duration_seconds_count{service_name="inventory",
http_response_status_code=~"5.."}[5m])) / sum(rate(...)) = 0.97 (> 0.05) depuis 14:03 ;
le debit total (denominateur) est stable -> ce sont les 5xx qui montent, pas le trafic
qui chute ; /health repond UP simultanement -> le processus sert encore.

## Source
runbooks/latence-elevee.md, section "Premiere verification : sante des dependances aval".

## Action recommandee (a valider par un humain, NON executee)
Appliquer l'etape 1 du runbook : verifier l'etat de la base (docker compose ps postgres,
logs postgres) AVANT tout redemarrage du service - redemarrer inventory ne resoudrait rien
tant que la base est arretee. Ne PAS redemarrer ni rollback sans confirmation humaine.
