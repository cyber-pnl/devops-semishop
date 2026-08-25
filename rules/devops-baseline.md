<!-- Jour 1 - TP 1.2 | enonce : cours/jour1/07-tp12-rediger-premiere-rule-devops.md | corrige source : cours/jour1/corriges/corrige-07-tp12-rediger-premiere-rule-devops.md -->

# Rule - Baseline DevOps

## Portee
S applique a toute generation par l assistant d IaC (Terraform, Ansible),
de scripts (Bash), de manifests Kubernetes et de pipelines CI/CD.
Ne remplace pas une rule plus specifique (securite, reseau) ajoutee ulterieurement.

## Regles
- Langue : prose et explications en francais ; commentaires de code et
  identifiants en anglais.
- Secrets : ne jamais inscrire de secret, cle ou mot de passe en clair.
  Referencer une variable d environnement ou un secret manager
  (ex. Secret Kubernetes, variable CI protegee).
- Tests et validation : proposer systematiquement les controles associes
  (test unitaire, `terraform validate`, `kubectl apply --dry-run=client`,
  scan). L assistant les propose, il ne les remplace pas.
- Scripts Bash : commencer par `set -euo pipefail` ; gerer les erreurs
  explicitement ; viser l idempotence quand c est pertinent.
- Manifests Kubernetes : toujours readiness + liveness probes, requests et
  limits CPU/memoire, labels standard (app, version). Pas d image en tag
  `latest` pour un deploiement.
- Sortie : un artefact a la fois, dans le format demande ; pas de prose
  superflue autour du livrable.
- Ambiguite : en cas d information manquante ou contradictoire, poser une
  question avant de generer plutot que d inventer une hypothese.
