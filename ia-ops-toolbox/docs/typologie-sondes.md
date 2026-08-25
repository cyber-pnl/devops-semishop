<!-- Jour 7 - TD 7.1 | enonce : cours/jour7/03-td71-typologie-sondes-signaux.md | grille de reference de la note formateur (construite en seance) -->

# Typologie des sondes et des signaux

Tableau de correspondance sonde -> signal -> question Ops :

| Sonde / agent      | Signal           | Question Ops                          | Actif/Passif | AIOps en aval            |
|--------------------|------------------|---------------------------------------|--------------|--------------------------|
| Sonde infra        | Métrique         | Les noeuds tiennent-ils la charge ?   | Passif       | Maintenance prédictive   |
| Sonde applicative  | Métrique + trace | Combien d'erreurs, et ou ça coince ?  | Passif       | Anomalies + diagnostic   |
| Sonde réseau       | Métrique         | Joignable depuis l'extérieur ?        | Actif        | Détection de dispo       |
| Synthetic          | Métrique         | La panne AVANT les utilisateurs ?     | Actif        | Détection precoce        |
| RUM                | Métrique (+trace)| Que vivent VRAIMENT les utilisateurs ?| Passif       | Anomalies côté client    |
| Exporter (base)    | Métrique         | La dépendance aval tient-elle ?       | Passif       | Diagnostic / prédictive  |
| OTel Collector     | Les 3            | Achemine-t-on tous les signaux ?      | Passif       | Tout (alimente le reste) |

Ancrage lab : dans SemiShop, la « sonde » applicative est l'instrumentation OpenTelemetry
des services (auto-instrumentation + compteur métier du TP 4.1), collectée par l'OTel
Collector — Prometheus ne scrape que le Collector (`:8889`), jamais les services.
