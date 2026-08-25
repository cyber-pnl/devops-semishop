<!-- Jour 3 - TD 3.1 | enonce : cours/jour3/02-td31-decoder-brief-client.md | exemple de reference conforme aux criteres formateur (3 colonnes, 5+ bloquantes, P1-P3, pieges soldes/Shadow AI/RGPD) - la grille reelle se construit en seance -->

# Grille de qualification — brief client SemiShop

Brief reçu : « moderniser notre DevOps et mettre de l'IA, notre plateforme de vente tourne
en microservices sur AWS, la doc est en retard, les équipes utilisent déjà ChatGPT de
leur côté, et il y a le pic des soldes dans trois mois. »

## Explicite / implicite / non-dits

| Explicite | Implicite | Non-dit à qualifier |
|-----------|-----------|---------------------|
| Moderniser le DevOps | Il existe déjà des pipelines (dette inconnue) | Quel est leur état réel : tests, scans, revues ? |
| « Mettre de l'IA » | Attente non spécifiée (outil ? agents ? RAG ?) | Quel problème l'IA doit-elle résoudre, mesuré comment ? |
| Sur AWS | Périmètre cloud contraint | Compte, régions, services autorisés, droits |
| Doc en retard | Dette documentaire | Le RAG héritera de cette dette (J4) : quoi de fiable ? |
| « Utilisent déjà ChatGPT » | Shadow AI actif | Quelles données y passent déjà (logs ? code ? clients ?) |
| Pic des soldes à 3 mois | Fenêtre de tir courte, gel probable | Date de gel des changements ; ce qui est réaliste avant |

## Questions de qualification priorisées

| P | Question | Si mal répondue... |
|---|----------|--------------------|
| P1 | Quelles données transitent déjà vers des outils IA non validés ? | risque RGPD/NDA actif : à traiter avant toute promesse |
| P1 | Quel périmètre AWS est autorisé (compte, régions, EKS ?) | la cible technique de la proposition tombe |
| P1 | Le pic des soldes est-il la date butoir, avec quelle date de gel ? | trajectoire irréaliste, crédibilité perdue |
| P1 | Qui décide et qui signera la politique d'usage IA ? | proposition sans porteur = sans suite |
| P1 | Existe-t-il tests/scans/revue obligatoires sur les pipelines ? | l'effort réel change d'ordre de grandeur |
| P2 | Où vivent les données sensibles et qui y accède ? | choix SaaS vs souverain impossible à argumenter |
| P3 | Quels runbooks existent et sont à jour ? | dimensionnement du chantier doc/RAG faux |
| P3 | Budget-enveloppe et appétence self-hosted ? | options non chiffrables |
