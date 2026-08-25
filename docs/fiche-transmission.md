<!-- Jour 10 - TP 10.3 | enonce : cours/jour10/05-tp03-fiche-transmission.md | corrige source : cours/jour10/corriges/corrige-05-tp03-fiche-transmission.md -->

# Fiche de transmission — fil rouge IA Ops

## 1. Livre
- Depot `ia-ops-toolbox` : <repoURL> (branche main protegee).
- Service fil-rouge : <langage/role>, teste, conteneurise, deploye via Argo CD
  sur <cluster bac a sable / EKS PoC>. Etat : Synced / Healthy.
- Pipeline CI : test -> scan (Trivy, Gitleaks) -> build -> publication -> bump GitOps,
  avec gates deterministes bloquants sur severite haute.
- GitOps : application Argo CD synchronisee depuis Git (diff, sync, drift, rollback demontres).
- RAG operationnel : corpus de <n> runbooks/metriques ; reponses citant leurs sources.
- Observabilite : /metrics expose, dashboard taux d'erreur + latence, alerte HighErrorRate.
- Dashboard FinOps/impact : couts cloud (labels) + IA (tokens), MTTR, cycle time.

## 2. Reprise
- Point d'entree : docs/procedure-reprise.md (redeploiement de zero verifie par le test du tiers).
- Acces requis : registry d'images, kubeconfig du cluster cible, endpoint LLM/embeddings.
- Temps estime de redeploiement : <ordre de grandeur, ex. 30-45 min sur cluster local>.
- Bascule EKS : documentee (kubeconfig, namespace personnel, ECR partage, ingress) ; parties non rejouees sur le cluster fourni signalees.

## 3. Vigilance
- Securite :
  - Aucun secret en clair (historique Git scanne par Gitleaks ; secrets externalises via secretRef).
  - Permissions MCP : lecture seule, namespace bac a sable ; aucune ecriture auto en prod.
  - RBAC actuel : <cluster-admin en bac a sable> -> A RESTREINDRE avant prod (Role/RoleBinding fins).
- Gouvernance IA :
  - Donnees interdites : secrets, donnees personnelles, code client sous NDA dans un SaaS public.
  - Toute action de production passe par validation humaine + gate deterministe.
  - Tracabilite : decisions structurantes et actions d'incident journalisees.
- Limites :
  - Chaine fonctionnelle en bac a sable ; reseau non durci -> NetworkPolicies et durcissement reseau avant prod (reco 2).
  - RAG degrade si corpus obsolete -> maintenance du corpus requise.
  - Etapes EKS non rejouees le cas echeant -> a valider sur le cluster PoC fourni (bascule documentee dans docs/procedure-reprise.md).

## 4. Recommandations (industrialisation, priorisees)
1. P1 (securite) : RBAC fin (Role/RoleBinding par namespace) + secrets manager (Vault/cloud KMS).
2. P1 (securite) : reseau durci, NetworkPolicies, restriction des egress.
3. P2 (robustesse) : observabilite etendue (traces Tempo, alerting affine), SLO formalises.
4. P2 (robustesse) : tests de charge + autoscaling (HPA) avant montee en charge.
5. P2 (valeur) : promotion multi-environnements GitOps (dev/staging/prod) via Argo CD.
