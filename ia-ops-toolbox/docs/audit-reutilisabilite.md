<!-- Jour 10 - TD 10.1 | enonce : cours/jour10/02-td01-revue-croisee-toolbox.md -->

# Audit de réutilisabilité — revue croisée (TD 10.1)

Grille des 5 axes (structure, conventions, exemples, maintenance, sécurité), notée 0-3 — exemple noté réel du corrigé :

| Axe | Note | Constat | Recommandation (priorité) |
|-----|------|---------|----------------------------|
| Structure | 3 | Les 10 dossiers présents, README à la racine, pas de dossier vide. | RAS. |
| Conventions | 2 | `docs/decisions.md` existe mais 2 ajouts récents non dates. | Dater les ajouts manquants (P2). |
| Exemples | 2 | `skills/` ne contient qu'un fichier squelette non fonctionnel. | Remplacer le squelette par une skill reelle ou retirer le dossier (P2). |
| Maintenance | 1 | `runbooks/latence-elevee.md` cite une ancienne métrique maison au lieu de `http_server_request_duration_seconds` (instrumentation OTel, J4). | Corriger la référence morte (P1, bloque la reprise du runbook). |
| Sécurité | 0 | Un token figure en clair dans `ci/.gitlab-ci.yml` (et dans l'historique). | Retirer + rotation du token + variable protégée (P1, bloquant). |

Écarts relevés et priorités de correction :

| Écart | Pourquoi c'est un problème | Comment le faire trouver à l'auditeur |
|-------|----------------------------|----------------------------------------|
| Secret en clair dans l'historique | Tout repreneur clone l'historique ; le secret est compromis. | Demander de scanner l'historique, pas seulement l'état courant. |
| Dossier annonce mais vide / squelette | Le dépôt pretend livrer ce qu'il ne livre pas. | Demander d'ouvrir un fichier par dossier et de vérifier qu'il est reel. |
| Runbook qui cite une métrique/chemin inexistant | Le repreneur suit une procédure qui ne fonctionne pas. | Croiser runbooks et code reel. |
| Recommandations non priorisees | Le repreneur ne sait par ou commencer. | Imposer P1/P2/P3 sur chaque recommandation. |
| Auto-audit complaisant | On ne voit pas les trous de son propre dépôt. | Rappeler que seul un tiers teste la réutilisation. |

Verdict type attendu : un dépôt « structurellement parfait et pratiquement inutile »
(dossiers vides, beau README) est recalé sur l'axe Exemples — chaque dossier livré doit
contenir au moins un artefact réel et fonctionnel.
