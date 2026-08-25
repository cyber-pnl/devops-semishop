<!-- Jour 5 - TP 5.1 (etape 1) | enonce : cours/jour5/04-tp51-conteneuriser-manifests.md -->

# Audit du Dockerfile du lab (service inventory)

Dockerfile audité : `semishop/services/inventory/Dockerfile` (python:3.12-slim, mono-stage, root).

| Critère | Verdict | Justification |
|---------|---------|---------------|
| Tag de base épingle | 🟢 OK | `python:3.12-slim` — reproductible, pas de `latest` |
| Hygiene pip | 🟢 OK | `PIP_NO_CACHE_DIR=1`, `--no-cache-dir` |
| `.dockerignore` | 🟢 OK | présent : exclut `.git/`, `tests/`, `.env`, caches |
| Cache de couches | 🟢 OK | `COPY requirements.txt` avant `COPY app` |
| `HEALTHCHECK` | 🔵 Info | pilote `depends_on: service_healthy` en Compose ; ignore par Kubernetes |
| `USER` non-root | 🟥 Manque | aucun `USER` : uvicorn tourne en root |
| Multi-stage | 🟨 Manque | mono-stage : l'outillage d'installation reste dans l'image |
| curl dans l'image | 🔵 Info | requis par le HEALTHCHECK Compose ; inutile cote K8s (probes httpGet) |

Conclusion : deux corrections structurantes — multi-stage (venv copié tel quel entre deux
étages de même base, opentelemetry-bootstrap installe dans le venv) et **non-root**
(`USER 10001`, vérifiable par `runAsNonRoot: true`). Le `HEALTHCHECK`/`curl` disparaît :
côté Kubernetes, les probes httpGet du Deployment le remplacent.
