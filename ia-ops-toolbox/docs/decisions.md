<!-- Jour 1 - TP 1.1 puis fil des jours | enonce : cours/jour1/06-tp11-initialiser-depot-ia-ops-toolbox.md | chaque rule/decision y est datee - entrees ajoutees aux TP 1.2, TD 2.2 et TP 6.3 -->

# Journal des decisions

Format : date | fichier | decision (raison en une ligne).
2026-08-17 | rules/devops-baseline.md | Creation (TP 1.2) : baseline de generation DevOps — francais, zero secret en clair, set -euo pipefail, probes + requests/limits, tests systematiques, question avant generation ambigue.
2026-08-18 | rules/k8s-hardening.md | Creation (TD 2.2) : capitalisation d'une erreur recurrente de l'assistant au TP 2.1 (limits omises) — regle corrective, verifiee non contradictoire avec devops-baseline.
2026-08-24 | decision de merge MR manifests | (TP 6.3) MR k8s/ approuvee par Guive Voss apres gates verts (gitleaks, trivy config) + revue IA consultative — la revue IA n'a bloque ni autorise, decision humaine tracee.
2026-08-24 | ci/.gitlab-ci.yml | (TP 6.1) Trivy avec --ignore-unfixed : les CVE HIGH sans correctif de la base python:3.12-slim ne bloquent pas la pipeline ; exception datee, a reevaluer a chaque bump de base.
