<!-- Jour 5 - TD 5.1 + TP 5.2 | enonce : cours/jour5/03-td51-cycle-gitops.md | procedure notee au TD 5.1, commandes validees live au TP 5.2 (kind + Argo CD 3.5.1) -->

# Rollback GitOps — procédure

Principe : on ne « répare » jamais le cluster à la main. Git est la source de vérité ;
revenir en arrière = revenir à un commit. Argo CD resynchronise.

```bash
# Voie A - depannage immediat (historique Argo CD)
argocd app history inventory
# ID  DATE                 REVISION
# 1   ...                  main (<sha-v1>)
# 2   ...                  main (<sha-v2>)
argocd app rollback inventory 1     # revient a la revision d historique 1

# Avec selfHeal actif : l app va vouloir resynchroniser vers Git (HEAD).
# => La voie A SEULE ne tient pas. Voie B obligatoire pour un rollback durable :

# Voie B - rollback canonique (durable)
git revert <sha-v2> --no-edit        # annule le commit "3 replicas"
git push
argocd app get inventory             # Synced + Healthy, replicas de retour a 2
```

Rappels vérifiés en séance : un `kubectl scale` manuel (drift) est re-corrigé par
`selfHeal` en quelques secondes — la modification directe du cluster ne survit pas.
Le rollback par `git revert` garde l'historique auditable (jamais de `push --force`).
