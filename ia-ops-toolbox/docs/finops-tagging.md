<!-- Jour 8 - TD 8.1 | enonce : cours/jour8/02-td81-arborescence-couts.md | arborescence cible co-construite en seance (note formateur) -->

# Arborescence d'allocation des coûts — conventions de tags

Arborescence cible (co-construite au TD 8.1) :

```text
Organisation
  team=ops-data
    app=inventory        (le service SemiShop du participant)
      env=prod
        service | postgres | qdrant/vector-store
      env=staging
        ...
  [IDLE cluster : hors arbo applicative]
```

Conventions retenues :

| Dimension | Valeurs (exemples) | Portée |
|-----------|--------------------|--------|
| `team` | ops-data | qui paye / qui décide |
| `app` | inventory (le service SemiShop du participant) | quoi |
| `env` | prod, staging | où |

Trois règles de séance : casse unique (`app`, jamais `App`) ; 3-4 dimensions maximum
(au-delà, ingérable) ; l'**idle du cluster reste hors arborescence applicative** — c'est un
coût de capacité, à qui appartient un noeud vide se décide en comité, pas par tag.
C'est la clé d'allocation d'OpenCost (coût par label/namespace) : un objet non taggé =
un coût non attribuable = un coût contesté.
