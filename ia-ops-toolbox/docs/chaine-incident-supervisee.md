<!-- Jour 9 - TD 9.1 | enonce : cours/jour9/02-td01-decomposer-chaine-supervisee.md -->

# Chaîne agentique de résolution d'incident — décomposition supervisée

Schéma annoté au TD 9.1 (les sept étapes ; le gate de validation humaine est non contournable) :

```mermaid
flowchart LR
    subgraph t_cible ["Ce qu'on va produire (schema annote)"]
        direction TB
        spacer_1[ ]
        style spacer_1 width:0px,height:0px,fill:none,stroke:none
        t_alerte["Alerte<br/>HighLatency"] -->|"a annoter"| t_chaine["Chaine<br/>decomposee"]
        t_chaine -->|"a marquer"| t_gates["Gates de<br/>validation"]
        spacer_1 ~~~ t_alerte
    end

    t_gates -->|"definit"| t_cr["Format du<br/>compte rendu"]

    style t_gates fill:#ffb3b3,stroke:#cc0000,stroke-width:2px
```

Annotations de séance : la collecte (MCP) est en lecture seule ; le diagnostic cite ses
sources (RAG, runbooks J4) ; la proposition est UNE action réversible à la fois ;
l'exécution est journalisée (qui a validé, quand) ; le compte rendu alimente le corpus.

Schéma annoté complété (forme ASCII de l'énoncé, étiquettes posées) :

```text
[Alerte] --(detection auto)--> [Collecte MCP RO] --(gate: read-only? namespace autorise?)--> [Diagnostic RAG]
   --(proposition IA)--> [Proposition decidable] ==[VALIDATION HUMAINE]==> [Execution tracee]
   --> [Compte rendu post-incident]

Legende des aretes :
  --(...)--> proposition IA ou collecte automatisee
  ==[...]==> validation humaine OBLIGATOIRE
  (gate: ...) controle deterministe non-IA
```

Tableau des actions sensibles (décidé en séance) :

| Action candidate | Sensible ? | Niveau de validation |
|------------------|-----------|----------------------|
| `kubectl -n fil-rouge get pods` (lecture) | Non | Aucune (automatisable) |
| `kubectl -n fil-rouge scale deployment/inventory --replicas=4` (bac a sable) | Oui, mais réversible | Validation simple (1 opérateur) |
| `kubectl delete pod` (prod) | Oui, irréversible local | Validation renforcée (2 validateurs) |

Gabarit de compte rendu post-incident (les six champs minimum, figés pour le TP 9.1) :

- Symptôme
- Contexte collecté
- Hypothèses
- Action validée (par qui, quand)
- Résultat observé
- Leçon / mise à jour de runbook
