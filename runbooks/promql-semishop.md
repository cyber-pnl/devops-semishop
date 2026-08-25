<!-- Jour 4 - TD 4.1 + TP 4.1 | enonce : cours/jour4/02-td01-chaine-observabilite.md -->

# PromQL de référence — SemiShop

Requêtes archivées au TD 4.1 / TP 4.1, vérifiées live sur le lab (Prometheus 3.13.2).
Convention sémantique stable : `http_server_request_duration_seconds_*`, labels
`service_name`, `http_response_status_code`, `http_route`.

```promql
# Latence p95 par service (fenetre 5 min)
histogram_quantile(0.95,
  sum by (service_name, le) (rate(http_server_request_duration_seconds_bucket[5m])))

# Taux d'erreur 5xx du service inventory (ratio 0..1)
sum(rate(http_server_request_duration_seconds_count{service_name="inventory",http_response_status_code=~"5.."}[5m]))
  /
sum(rate(http_server_request_duration_seconds_count{service_name="inventory"}[5m]))

# Compteur metier (TP 4.1) : reservations par resultat
sum by (resultat) (rate(semishop_stock_reservations_total[5m]))
```

Piège vérifié en séance : une boucle de trafic avec un timeout client < 3 s n'enregistre
AUCUN 5xx côté serveur pendant la panne base (le client coupe avant la réponse) —
toujours `--max-time 8` ou plus pour observer l'erreur.
