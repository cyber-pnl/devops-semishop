<!-- Jour 6 - TP 6.3 | enonce : cours/jour6/05-tp03-revue-mr-assistee.md | corrige source : cours/jour6/corriges/corrige-05-tp03-revue-mr-assistee.md | Progression : nom de fichier non impose par l enonce (le commentaire se poste sur la MR) -->

## Revue MR - bump image inventory + variable d'environnement  (auteur: Guive Voss)

### Etat des gates (decisionnaires)
- Gitleaks (secrets) : VERT
- trivy config (misconfigurations k8s/) : ROUGE - 1 HIGH sur k8s/deployment.yaml
  (conteneur lance en mode privilegie : privileged: true ajoute par la MR)
=> La MR n'est PAS mergeable en l'etat : un gate est rouge.

### Revue IA (consultative - ne leve aucun gate)
**Securite**
- [majeure] k8s/deployment.yaml:34 - DATABASE_URL est posee en clair dans env avec
  le mot de passe inclus. Suggestion : la tirer d'un Secret (secretKeyRef).
- [bloquante cote gate] Le privileged: true signale par trivy config doit etre
  retire ou trace en exception.

**Qualite**
- [mineure] k8s/deployment.yaml - labels dupliques entre template et selector ;
  factoriser via les conventions du depot.

**Coherence**
- [majeure] k8s/deployment.yaml:28 - containerPort passe a 8080 alors que le
  service inventory ecoute sur 8085 (EXPOSE du Dockerfile, probe /health sur 8085).
- [majeure] le tag d'image ne correspond pas au SHA du dernier build publie.

### Remarques IA ecartees (filtrage)
- "Les manifests sont sains" : ECARTEE - contredit le gate trivy config (HIGH). Le gate prime.
- "Renommer le label app en application" : ECARTEE - cosmetique, hors perimetre.

### Conclusion
Revue consultative fournie. Decision de merge : voir trace ci-dessous. Le gate
trivy config rouge bloque le merge independamment de cette revue.
