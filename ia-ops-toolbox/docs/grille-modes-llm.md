<!-- Jour 1 - TD 1.2 | enonce : cours/jour1/05-td12-comparer-modes-deploiement-llm.md | grille remplie en seance - reutilisee au Jour 3 (note de cadrage) et au Jour 8 (arbitrage de cout) -->

# Grille — modes de déploiement d'un LLM

| Axe | SaaS public | SaaS privé/dédié | Self-hosted | Souverain (NeoGen) |
|-----|-------------|------------------|-------------|--------------------|
| Confidentialité | données sortent vers tiers | isolement contractuel | restent chez vous | restent dans le périmètre |
| Coût | à l'usage (tokens) | usage + premium | infra+GPU+ops | infra GPU dédiée |
| Latence | faible (mutualise) | faible | variable selon GPU | variable |
| Souveraineté | faible | moyenne | élevée | maximale |
| Maintenance | nulle | faible | à votre charge | à votre charge |
| Cas Ops adapte | doc publique, squelettes | besoin entreprise isolé | données internes | données NDA/reglementaires |

**Recommandation type (cas client SemiShop)** : pour des logs sous NDA portant des données
clients : self-hosted ou souverain (NéoGen) ; à défaut, anonymisation préalable obligatoire
avant tout SaaS. Critère de tête : où vivent les données — le coût vient après.
