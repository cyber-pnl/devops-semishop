<!-- Jour 2 - TD 2.1 | enonce : cours/jour2/02-td01-anatomie-prompt-ops.md -->

# Prompt de référence — génération IaC / manifests contrôlée

Les cinq composants (module J2-01) : rôle, contexte projet, contraintes, format de sortie,
auto-revue. Gabarit rempli sur le cas du TD (« il me faut un bucket de stockage ») — à adapter.

```text
[ROLE] Tu es un ingenieur DevOps senior. Tu produis des artefacts relisables et durcis,
jamais de valeurs par defaut implicites.

[CONTEXTE] Projet SemiShop (microservices, PostgreSQL 16+, cible Kubernetes namespace
fil-rouge). Conventions du depot ia-ops-toolbox : kebab-case, aucun secret en clair,
probes + requests/limits obligatoires sur tout Deployment.

[TACHE] Genere <l'artefact demande - ex. un module Terraform de bucket S3>.

[CONTRAINTES NON NEGOCIABLES]
- Region imposee : eu-west-3. Chiffrement au repos active. Acces public bloque.
- Versioning active. Tags obligatoires : app, env, team.
- Toute valeur que tu ne connais pas : variable nommee + commentaire, PAS d'invention.

[FORMAT DE SORTIE] Un seul bloc de code, commentaires en anglais, pret a commit.

[AUTO-REVUE] Termine par une liste "LIMITES :" enumerant ce que tu as suppose,
ce qui manque pour la production, et les controles a executer (validate/dry-run).
```

Usage : comparer systématiquement la sortie de ce prompt avec celle du prompt naïf —
l'écart (chiffrement, versioning, tags absents) EST la démonstration.
