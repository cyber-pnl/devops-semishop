<!-- Jour 10 - TP 10.2 | enonce : cours/jour10/04-tp02-documentation-schemas.md | corrige source : cours/jour10/corriges/corrige-04-tp02-documentation-schemas.md | Progression : le README evolue des le TP 1.1 ; version finale complete ici -->

# ia-ops-toolbox

Boite a outils IA Ops versionnee et microservice fil rouge : rules, skills,
plans, prompts, runbooks, configs MCP/RAG, snippets CI/CD, manifests Kubernetes
et dashboards. Le service fil rouge est teste, conteneurise, deploye via GitOps
(Argo CD), observe et diagnostique par une chaine IA Ops supervisee.

## Prerequis
- Outils : git, docker, kubectl >= 1.27 (🟣 a verifier la version cible),
  argocd CLI, un cluster (kind local, ou l EKS PoC fourni).
- Acces : registry d'images, kubeconfig du cluster, endpoint LLM/embeddings.

## Demarrage rapide
    git clone <repoURL> && cd ia-ops-toolbox     # 1. cloner
    kind create cluster --name ia-ops            # 2. cluster local (ou kubeconfig EKS)
    kubectl apply -f k8s/                         # 3. deployer (ou via Argo CD, voir reprise)
    kubectl get pods -n fil-rouge                # 4. verifier : pods Running
    curl -I http://<service>/health              # 5. verifier : 200 OK

## Reprise complete
Voir docs/procedure-reprise.md (redeploiement de zero, GitOps, bascule EKS).

## Conventions
- 1 fichier rule = 1 preoccupation ; nommage kebab-case ; prefixe par domaine.
- Toute piece ajoutee est datee et justifiee dans docs/decisions.md.
- Aucun secret en clair : secret manager / variable protegee / secretRef K8s.
