<!-- Jour 1 - TD 1.1 | enonce : cours/jour1/04-td11-cartographier-chaine-ia-ops.md -->

# Chaîne IA Ops — cas « déploiement du service inventory avec assistance IA »

Schéma construit collectivement au TD 1.1. Trois natures d'interaction : proposition IA,
gate déterministe, validation humaine. Toute action sensible (écriture prod, suppression,
secret) passe par une validation humaine — sans exception.

```mermaid
flowchart LR
    t_ing["Ingenieur"] -->|"demande"| t_ia["Assistant IA"]
    t_ctx["rules / skills / plans<br/>(ia-ops-toolbox)"] -->|"contexte"| t_ia
    t_ia -->|"PROPOSITION : manifest k8s"| t_gate1["GATE : kubectl apply --dry-run"]
    t_gate1 -->|"vert"| t_mr["Merge request"]
    t_gate1 -->|"rouge : retour"| t_ia
    t_mr -->|"GATE : CI tests + scans"| t_gate2["Pipeline"]
    t_gate2 -->|"vert"| t_val["VALIDATION HUMAINE<br/>revue + merge"]
    t_val -->|"approuve"| t_git["Git (source de verite)"]
    t_git -->|"sync declaratif"| t_k8s["Kubernetes"]
    t_ia -.->|"lecture seule via MCP"| t_k8s
    t_ia -.->|"lecture"| t_obs["Observabilite"]
```

Lecture des arêtes : plein = flux de livraison ; pointillé = lecture seule (jamais d'écriture
directe de l'IA vers un système cible). Les actions sensibles identifiées en séance :
`kubectl delete`, écriture de Secret, `git push --force`, toute commande en namespace de prod.
