<!-- Jour 4 - TP 4.2 | enonce : cours/jour4/05-tp02-corpus-exploitation.md | corrige source : cours/jour4/corriges/corrige-05-tp02-corpus-exploitation.md -->

# Fiche metriques - service inventory
date_maj: 2026-08-15

## http_server_request_duration_seconds
- Type : histogram (_bucket, _sum, _count)
- Labels : service_name, http_response_status_code
- Mesure : duree des requetes HTTP en secondes (auto-instrumentation OTel).
- Lecture : histogram_quantile(0.95, sum by (le) (rate(http_server_request_duration_seconds_bucket{service_name="inventory"}[5m]))).
- Plage normale : p95 < 300 ms ; seuil d'alerte a 800 ms.

## semishop_stock_reservations_total
- Type : counter
- Labels : service_name, resultat (acceptee / refusee)
- Mesure : reservations de stock traitees par inventory (metrique metier TP 4.1).
- Lecture : sum by (resultat) (rate(semishop_stock_reservations_total[5m])).
- Plage normale : part des refus < 5 % en regime nominal. Un pic de refus
  signale un stock epuise ou une rafale anormale de demandes.

## Saturation (cote conteneur)
- Source : docker stats (CPU/memoire du conteneur semishop-inventory).
- Plage normale : CPU sous 70 % de la limite en regime nominal.
