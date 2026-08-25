<!-- Jour 1 - TP 1.3 | enonce : cours/jour1/08-tp13-fiche-cadrage-fil-rouge.md | corrige source : cours/jour1/corriges/corrige-08-tp13-fiche-cadrage-fil-rouge.md -->

# Fil rouge - fiche de cadrage

## Service
- Nom : inventory (service Stocks de SemiShop)
- Techno : Python 3.12 / FastAPI 0.115.6
- Role metier : gere le stock disponible et reserve par produit,
  avec reservation et liberation de quantites.
- Port : 8085 ; base : inventory_db ; route Traefik : /api/inventory.

## Existant (fourni par le lab)
- Tests : pytest (tests/test_api.py, tests/test_reservation_logic.py),
  executables sans PostgreSQL (SQLite temporaire).
- Conteneurisation : Dockerfile fourni, image de base python:3.12-slim,
  healthcheck sur /health.
- Instrumentation : OpenTelemetry applique au lancement
  (opentelemetry-instrument) ; traces, metriques et logs exportes en
  OTLP vers le collector.
- Variables : DATABASE_URL (PostgreSQL via psycopg) ; OTEL_* fournies
  par le compose.

## A produire (dans ia-ops-toolbox)
- Manifests Kubernetes dans k8s/, pipeline CI dans ci/,
  runbooks dans runbooks/, dashboards dans dashboards/.

## Cible
- Local d abord : kind, namespace fil-rouge.
- Cloud : EKS PoC fourni par le formateur (namespace fil-rouge-<prenom>, cf. ressources/acces-eks-poc.md) ; kind en local si EKS indisponible.

## GitOps
- Depot declaratif : dossier k8s/ du depot ia-ops-toolbox.
- Synchronisation : Argo CD (diff, health, sync, rollback).

## Observabilite
- Metrique metier cible : reservations de stock refusees
  (reponses 409 sur POST /stocks/{produitId}/reservation).
- Metrique technique : latence des requetes HTTP
  (auto-instrumentation FastAPI, p95).
- Dashboard cible : panneau dedie inventory, a cote du dashboard
  provisionne "SemiShop - Vue d ensemble".
- Alerte cible : taux d erreur 5xx > 5% pendant 5 min.

## IA Ops
- Runbook RAG : runbooks/inventory-stock-insuffisant.md (corpus RAG).
- Serveur MCP envisage : lecture seule sur le namespace fil-rouge,
  pour collecter le contexte d un incident.
