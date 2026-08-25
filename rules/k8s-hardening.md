<!-- Jour 2 - TD 2.2 | enonce : cours/jour2/06-td02-capitaliser-erreur-rule.md | corrige source : cours/jour2/corriges/corrige-06-td02-capitaliser-erreur-rule.md -->

# Rule - Durcissement Kubernetes
## Portee
Tout manifeste Kubernetes genere ou modifie (Deployment, StatefulSet, DaemonSet, Job).
## Regles
- resources.requests ET resources.limits obligatoires (cpu + memory) sur chaque conteneur.
- Valeurs par defaut si non precisees :
  requests = { cpu: 100m, memory: 128Mi } ; limits = { cpu: 500m, memory: 256Mi }.
- Exception : services batch / jobs lourds, valeurs justifiees dans docs/decisions.md.
- securityContext : runAsNonRoot true, allowPrivilegeEscalation false, capabilities drop ALL.
- readinessProbe ET livenessProbe obligatoires si le conteneur expose un port HTTP.
## Verification
kubectl apply --dry-run=client doit passer ; un manifeste sans limits est rejete en revue.
