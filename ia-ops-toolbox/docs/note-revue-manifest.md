<!-- Jour 2 - TP 2.1 | enonce : cours/jour2/03-tp01-generer-durcir-iac-k8s.md | nom de fichier non impose ; la note vit a cote de l artefact dans docs/ -->

# Note de revue — manifest Kubernetes généré (TP 2.1)

Artefact : `k8s/deployment.yaml` + `k8s/service.yaml` (service `inventory`).

## Limites détectées dans la proposition initiale de l'assistant

1. **Probes absentes** — la première génération n'exposait ni readiness ni liveness.
   Corrigé : probes httpGet sur `/health:8085` (endpoint réel du service, vérifié dans
   `services/inventory/app/main.py` du lab).
2. **Secret en clair** — `DATABASE_URL` proposée en variable d'environnement littérale
   (mot de passe inclus). Corrigé : `envFrom.secretRef` vers `inventory-secrets`,
   valeurs hors Git.
3. **Ressources absentes** — pas de requests/limits (pod best-effort, évincé en premier).
   Corrigé : requests 100m/128Mi, limits 500m/256Mi.

## Ce que l'IA a sur-généré

- Un `HorizontalPodAutoscaler` non demandé (retiré : hors périmètre du TP).
- Des labels exotiques non conformes aux conventions du dépôt (réduits à `app` +
  `app.kubernetes.io/*`).

## Validation

`kubectl apply --dry-run=client -f k8s/` : OK. Erreur capitalisée en rule au TD 2.2
(`rules/k8s-hardening.md`).
