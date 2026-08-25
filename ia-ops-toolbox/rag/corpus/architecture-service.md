<!-- Jour 4 - TP 4.2 | enonce : cours/jour4/05-tp02-corpus-exploitation.md | corrige source : cours/jour4/corriges/corrige-05-tp02-corpus-exploitation.md -->

# Architecture - service inventory (SemiShop)
date_maj: 2026-08-15

## Composants
- inventory : service FastAPI (port 8085), gestion des stocks produits.
  Endpoints principaux : GET /stocks/{id}, POST /stocks/{id}/reservation,
  POST /stocks/{id}/liberation, PUT /stocks/{id}, GET /health.
- Base de donnees : PostgreSQL, base dediee inventory_db.
- Entree : Traefik route /api/inventory (StripPrefix) vers inventory:8085 ;
  acces direct DEV sur localhost:8085.

## Observabilite
- Auto-instrumentation OpenTelemetry (opentelemetry-instrument), export OTLP
  vers otel-collector:4318 ; metriques exposees par le collector en :8889,
  scrapees par Prometheus ; dashboards Grafana.

## Dependances et points de fragilite
- Latence de inventory_db -> impacte directement la duree des requetes.
- Rafale de reservations -> refus 409 en masse et saturation CPU
  (cf. incident 2026-07-16).
- Arret du collector -> perte de TOUTES les metriques (pas seulement inventory).
