<!-- Jour 6 - TD 6.1 | enonce : cours/jour6/02-td01-cartographier-gates.md | cartographie de reference conforme a l enonce (le TD la construit au tableau) - livrable attendu : docs/cartographie-gates-pipeline.md -->

# Cartographie des gates — pipeline du fil rouge

Ce qui BLOQUE (gate déterministe, verdict par code de sortie) vs ce qui AIDE
(assistance IA, jamais décisionnaire).

```mermaid
flowchart LR
    t_test["Tests unitaires<br/>GATE bloquant"] --> t_lint["Lint + analyse statique<br/>GATE bloquant"]
    t_lint --> t_leak["Gitleaks<br/>GATE bloquant"]
    t_leak --> t_build["Build image"]
    t_build --> t_trivy["Trivy HIGH/CRITICAL<br/>GATE bloquant"]
    t_trivy --> t_pub["Publication registry"]
    t_pub --> t_bump["Bump GitOps<br/>(commit tag)"]
    t_ia1["IA : generation du pipeline"] -.->|"aide, non bloquant"| t_test
    t_ia2["IA : explication d'echec"] -.->|"aide"| t_build
    t_ia3["IA : revue de MR"] -.->|"aide"| t_bump
```

| Outil / étape | Position dans la pipeline | Bloquant ? | Pourquoi |
|---------------|---------------------------|------------|----------|
| Tests unitaires (pytest) | test | 🟥 oui | régression = arrêt immédiat |
| Lint / analyse statique | analyse statique | 🟥 oui | reproductible, verdict binaire |
| Gitleaks | analyse statique (avant build) | 🟥 oui | un secret fuité = incident, pas un avis |
| Trivy (image, HIGH/CRITICAL) | scan (après build — une image doit exister) | 🟥 oui | CVE connue = dette non négociable |
| Génération / explication IA | transverse | ⚪ non | aide au diagnostic, non reproductible |
| Revue de MR assistée | avant merge | ⚪ non | consultative ; la décision reste humaine |

Deux pièges vus en séance : Trivy *image* placé avant le build (il scanne une image — elle
n'existe pas encore) ; et un job LLM gardé « en condition de blocage » (non reproductible,
non auditable — un gate rend un verdict sans IA).
