<!-- Jour 8 - TP 8.1 | enonce : cours/jour8/04-tp81-dashboard-couts-impact.md | corrige source : cours/jour8/corriges/corrige-04-tp81-dashboard-couts-impact.md -->

# Lecture du dashboard FinOps + impact - fil-rouge

## Message principal
Sur les 3 derniers mois, le MTTR median des incidents de latence est passe
de 58 min a 24 min (panel "MTTR avant/apres"), CORELE A l'adoption du
diagnostic assiste par RAG (J7). Correlation, non causalite : l'equipe a
aussi gagne en experience sur la periode.

## Cout associe
Le cout IA des diagnostics (source Langfuse, tag use-case=diagnostic-incident)
represente environ 35 EUR/mois (fictif), a comparer au cout d'une indisponibilite
prolongee evitee (estimation, non mesure).

## Sources
- Couts cloud : OpenCost (allocation par label app/env).
- Couts IA : Langfuse (generation + embedding, tag use-case).
- Impact : historique d'incidents + Alertmanager.

## Limites
- Les couts evites sont une estimation, pas une mesure.
- La baisse de MTTR est corelee, pas prouvee causale.
