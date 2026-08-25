# Jour 6 - TP 6.1 | enonce : cours/jour6/03-tp01-construire-pipeline.md | corrige source : cours/jour6/corriges/corrige-03-tp01-construire-pipeline.md

#!/usr/bin/env bash
# ci/update-image-tag.sh <nouveau-tag>
# Bump du tag d'image inventory dans ia-ops-toolbox/k8s/deployment.yaml.
# Idempotent : relance avec le meme tag => aucun commit.
set -euo pipefail
IFS=$'\n\t'

NEW_TAG="${1:?usage: update-image-tag.sh <tag>}"
# GITOPS_REPO : URL https du depot ia-ops-toolbox (variable CI).
# GITOPS_TOKEN : jeton de push dedie, perimetre minimal (variable CI protegee).
GITOPS_REPO="${GITOPS_REPO:?definir GITOPS_REPO}"
GITOPS_TOKEN="${GITOPS_TOKEN:?definir GITOPS_TOKEN}"
MANIFEST="k8s/deployment.yaml"                 # chemin suivi par l'Application Argo CD (J5)
IMAGE_REPO="${IMAGE_REPO:-registry.example.com/groupe/inventory}"  # adapter au registry reel

WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT

# Clone du depot declaratif avec le jeton dedie (jamais le jeton applicatif).
# GitLab : oauth2:<token>@... ; GitHub : x-access-token:<token>@...
git clone --depth 1 "https://oauth2:${GITOPS_TOKEN}@${GITOPS_REPO#https://}" "$WORKDIR/toolbox"
cd "$WORKDIR/toolbox"

[[ -f "$MANIFEST" ]] || { echo "manifest introuvable: $MANIFEST" >&2; exit 1; }

# Remplace 'image: <repo>:<ancien>' par le nouveau tag (ancrage sur le repo pour ne pas toucher d'autres images).
sed -i -E "s|(image:[[:space:]]*${IMAGE_REPO}):.*|\1:${NEW_TAG}|" "$MANIFEST"

# Garde d'idempotence : rien a committer si le tag est inchange.
if git diff --quiet -- "$MANIFEST"; then
  echo "Tag deja a jour ($NEW_TAG) : aucun commit."
  exit 0
fi

# Identite Git de CI (eviter un commit sans auteur).
git config user.email "ci@ia-ops-toolbox.local"
git config user.name "ia-ops-ci"

git add "$MANIFEST"
git commit -m "chore(gitops): bump inventory image to ${NEW_TAG}"
git push origin HEAD
echo "Bump GitOps effectue : ${IMAGE_REPO}:${NEW_TAG}"
