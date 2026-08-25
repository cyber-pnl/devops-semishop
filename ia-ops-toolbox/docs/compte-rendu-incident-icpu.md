<!-- Jour 9 - TP 9.1 | enonce : cours/jour9/03-tp01-incident-runbook-rag.md | corrige source : cours/jour9/corriges/corrige-03-tp01-incident-runbook-rag.md | Progression : nom de fichier non impose par l enonce -->

# Compte rendu post-incident — latence service inventory

- Symptome        : p95 > 800 ms, alerte HighLatency firing a 14:12.
- Contexte (RO)   : CPU ~95% de la limite, pas d'OOM, 0 restart, pas d'erreur applicative.
- Hypotheses      : sous-dimensionnement replicas (source : rag/corpus/latence-elevee.md).
- Action validee  : scale 2 -> 4 replicas. APPROUVE par Guive Voss a 14:19.
- Execution       : 14:19, kubectl -n fil-rouge scale deployment/inventory --replicas=4.
- Resultat        : p95 = 410 ms a 14:22 ; alerte resolved.
- Lecon           : limite RAG notee (dependance lente + limite CPU non couvertes) ;
                    runbook mis a jour.
- GitOps          : scale a porter dans Git (selfHeal sinon le ramene a l'etat declare).
- Tracabilite     : qui (Guive Voss) / quoi (scale 4) / quand (14:19).
- Plan de demo    : creneau incident du plan (J8) mis a jour avec cette sequence.
