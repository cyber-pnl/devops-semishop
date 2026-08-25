<!-- Jour 8 - TP 8.3 | enonce : cours/jour8/07-tp83-plan-demonstration.md | corrige source : cours/jour8/corriges/corrige-07-tp83-plan-demonstration.md | Progression : creneau incident reserve, complete au TP 9.1 (Jour 9) -->

# Plan de demonstration - fil-rouge (deroule minute)

| Temps | Etape | Ce qu'on montre | Ce qu'on dit |
|-------|-------|-----------------|--------------|
| 0-2 | Cadrage | Schema de la chaine | Ce que le fil rouge demontre de bout en bout |
| 2-5 | CI/CD + scans | Pipeline vert, puis test casse -> bloque | Les gates deterministes sont decisionnaires |
| 5-8 | K8s + GitOps | Argo CD : diff, sync, health ; un rollback | Git est la source de verite |
| 8-11 | Supervision | Dashboard Grafana, taux d'erreur, alerte | On observe avant de diagnostiquer |
| 11-15 | Diagnostic IA supervise | CRENEAU RESERVE (complete apres J9) | L'IA propose, l'humain valide, l'action est tracee |
| 15-18 | Valeur | Dashboard finops-impact : MTTR avant/apres, cout IA | Ce que la chaine coute et rapporte |
| 18-20 | Limites | Liste des risques residuels | Ce qui n'est pas couvert, et pourquoi |

## Durcissement avant demo

| Axe | Etat actuel | Action restante |
|-----|-------------|-----------------|
| Secrets | K8s secrets externalises, rien en clair dans Git (J5) | Verifier qu'aucun token n'apparait dans les transcripts/logs de demo |
| Permissions | MCP en lecture seule, namespace fil-rouge (J5) | Confirmer qu'aucune ecriture prod n'est possible |
| Validation humaine | Gates de pipeline en place (J6) ; gate avant action sur le cluster a construire en J9 | Scenariser le moment de validation pour qu'il soit visible |
| Reproductibilite | README + manifests versionnes | Verifier qu'un tiers redeploie depuis la doc seule |
| Limites assumees | 3 limites identifiees et listees (section ci-dessous) | Les enoncer soi-meme pendant la demo (creneau 18-20 du deroule) |

## Limites et risques residuels (a enoncer)

- La chaine ne couvre pas encore les incidents reseau.
- Les couts evites du dashboard sont des estimations, non mesurees.
- Le RAG depend de la fraicheur du corpus (runbook obsolete = reponse degradee, J4).
