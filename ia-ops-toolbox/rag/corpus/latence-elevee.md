<!-- Jour 4 - TP 4.2 | enonce : cours/jour4/05-tp02-corpus-exploitation.md | corrige source : cours/jour4/corriges/corrige-05-tp02-corpus-exploitation.md -->

# Runbook - latence elevee service inventory
date_maj: 2026-08-15

## Symptome
La p95 des requetes HTTP d'inventory depasse 800 ms pendant plus de 5 minutes,
ou le taux de reponses 5xx depasse 5 %. Alerte associee : HighErrorRate / HighLatency.

## Verifications
1. Saturation CPU/memoire du conteneur : docker stats semishop-inventory.
   Si CPU proche de la limite -> piste sous-dimensionnement.
2. Base de donnees : sante de PostgreSQL et de la base inventory_db
   (connexions saturees, requetes lentes, timeouts).
3. Pic de trafic : le debit HTTP d'inventory est-il en hausse anormale ?
   Comparer au profil habituel sur le dashboard.
4. Chaine de collecte : si TOUTES les metriques ont disparu, verifier
   le conteneur semishop-otel-collector avant d'incriminer le service.

## Actions
- Si CPU sature et trafic legitime : augmenter les ressources ou repliquer.
- Si inventory_db en cause : verifier les connexions, redemarrer proprement.
- Si trafic anormal : verifier s'il s'agit d'un abus / d'une boucle d'appels.
- Toute action de production passe par validation humaine.

## Sources
Dashboard Inventory - Metier ; metriques http_server_request_duration_seconds,
semishop_stock_reservations_total.
