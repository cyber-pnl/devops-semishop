<!-- Jour 8 - TP 8.2 | enonce : cours/jour8/06-tp82-budgets-seuils.md | corrige source : cours/jour8/corriges/corrige-06-tp82-budgets-seuils.md -->

# Budgets et alertes - fil-rouge (montants fictifs, a calibrer en mission)

| Domaine | Budget mensuel | Warning | Critique | Action | Responsable |
|---------|----------------|---------|----------|--------|-------------|
| Cloud - namespace fil-rouge (prod) | 1000 EUR (fictif) | 80% (800 EUR) | 100% (1000 EUR) | Warning : revue capacite, identifier le poste en hausse. Critique : escalade + decision (rightsizing des requests du service, scale down). | Lead Ops |
| Cloud - hors-prod | 300 EUR (fictif) | 80% (240 EUR) | 100% (300 EUR) | Warning : verifier extinction nocturne active. Critique : forcer l'extinction des env inutilises. | Lead Ops |
| IA - tokens diagnostic | 60 EUR (fictif) | 75% (45 EUR) | 100% (60 EUR) | Warning : verifier taille de contexte / activer cache de prompt. Critique : evaluer modele economique ou bascule self-hosted si volume soutenu. | Lead Ops |

## Justification des seuils
- Warning a 75-80% : laisse une marge de reaction avant le depassement reel.
  Plus bas (50%) genererait des alertes frequentes ignorees (bruit).
- Critique a 100% : declenche l'escalade et une decision, pas une simple notification.

## Traduction technique (hors perimetre de ce TP, pour reference)
- Cloud : alertes budget cote fournisseur (budgets cloud) ou regle Prometheus
  sur la metrique de cout OpenCost.
- IA : seuil sur le cout cumule Langfuse par use-case (export/alerte).
