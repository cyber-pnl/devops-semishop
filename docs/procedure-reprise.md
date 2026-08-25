<!-- Jour 10 - TP 10.2 | enonce : cours/jour10/04-tp02-documentation-schemas.md | corrige source : cours/jour10/corriges/corrige-04-tp02-documentation-schemas.md -->

# Procedure de reprise — ia-ops-toolbox

## Prerequis
git, docker, kubectl, argocd CLI ; acces registry, cluster, endpoint LLM/RAG.

## Etapes (cluster bac a sable)
1. Cloner le depot.            git clone <repoURL>
   Verif : le dossier k8s/ existe.
2. Creer le cluster.           kind create cluster --name ia-ops
   Verif : kubectl get nodes -> Ready.
3. Installer Argo CD.          kubectl create ns argocd && kubectl apply -n argocd -f <manifest argocd>
   Verif : kubectl get pods -n argocd -> Running.
4. Declarer l'application.     kubectl apply -f argocd/application.yaml
   Verif : argocd app get inventory -> Synced/Healthy.
5. Verifier le service.        curl -I http://<service>/health
   Verif : 200 OK.

## Bascule EKS (cluster PoC fourni — voir ressources/acces-eks-poc.md)
- Recuperer le kubeconfig EKS : aws eks update-kubeconfig --name <CLUSTER> --region <REGION>   # 🟣 a verifier
  Verif : kubectl get nodes -> 3 noeuds Ready.
- Travailler dans le namespace personnel : -n fil-rouge-<prenom> sur chaque commande kubectl.
- Registry : ECR partage, tags prefixes du prenom (<prenom>-<version>) ; docker login via aws ecr get-login-password.
- Ressources reduites du PoC : requests 50m/64Mi, limits 250m/128Mi, replicas 1.
- L'application se declare sur l'Argo CD du formateur (etapes 4 a 5) ; adapter l'ingress au cluster fourni.
- Distinguer ce qui a ete rejoue sur le cluster fourni de ce qui reste a valider.
