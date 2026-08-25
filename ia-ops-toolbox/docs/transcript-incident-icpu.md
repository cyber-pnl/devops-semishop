<!-- Jour 9 - TP 9.1 | enonce : cours/jour9/03-tp01-incident-runbook-rag.md | corrige source : cours/jour9/corriges/corrige-03-tp01-incident-runbook-rag.md | Progression : nom de fichier impose par l enonce (etape 4 : sept etapes, gate materialise, horodatages) -->

# Transcript - chaine supervisee (incident I-CPU)

```text
[14:12] 1. Detection   : alerte HighLatency = firing (p95 > 800 ms depuis > 5 min).
[14:14] 2. Collecte    : MCP read-only, namespace fil-rouge — top pod CPU ~95%,
                         events sans OOMKilled, 0 restart, pas d'erreur applicative.
[14:16] 3. Diagnostic  : RAG sur rag/corpus/ — runbook latence-elevee.md
                         (Verifications #1, Actions #1) -> piste saturation CPU.
[14:18] 4. Proposition : scale 2 -> 4 replicas.
                         Impact : +CPU, p95 attendu en baisse. Risque : cout (2 pods).
                         Reversible : oui (scale 4 -> 2).
[14:18] 5. [VALIDATION HUMAINE REQUISE]
[14:19]    Decision    : APPROUVE par Guive Voss (astreinte).
[14:19] 6. Execution   : kubectl -n fil-rouge scale deployment/inventory --replicas=4
[14:22]    Resultat    : p95 = 410 ms (< 800 ms) ; alerte = resolved.
[14:25] 7. Compte rendu: redige (docs/) + runbook incident-augmente.md mis a jour ;
                         creneau incident du plan de demonstration (J8) complete.
```
