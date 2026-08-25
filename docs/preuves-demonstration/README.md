<!-- Jour 10 - TP 10.1 | enonce : cours/jour10/03-tp01-demonstration-bout-en-bout.md -->

# Preuves de la démonstration bout en bout

Rangement attendu (TP 10.1) — une preuve par maillon de la chaîne :

| Maillon | Preuve attendue | Fichier |
|---------|-----------------|---------|
| Tests | sortie pytest verte (31 tests) | `01-pytest.txt` |
| Pipeline CI | capture du run vert (gates inclus) + capture du run rouge (gate bloquant demontre) | `02-pipeline.png` |
| Image durcie | `docker inspect` (USER 10001) + tag versionné | `03-image.txt` |
| Argo CD | capture Synced/Healthy + rollback démontré | `04-argocd.png` |
| Supervision | dashboard Grafana avec trafic réel | `05-grafana.png` |
| Diagnostic IA | transcript avec gate `[VALIDATION HUMAINE REQUISE]` | `06-diagnostic.md` |

La séquence rejouée est celle du plan (`docs/plan-demonstration.md`), créneau incident
inclus (complété au TP 9.1).
