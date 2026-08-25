<!-- Jour 9 - TP 9.2 | enonce : cours/jour9/05-tp02-classifieur-incidents-drift.md | corrige source : cours/jour9/corriges/corrige-05-tp02-classifieur-incidents-drift.md -->

# Fiche MLOps — classifieur d'incidents

## Modele et version
- Modele      : classifieur-incidents (categorise une alerte en reseau/applicatif/base)
- Version     : v1.2
- Alias prod  : @champion -> v1.2
- Lineage     : entraine le 2026-06-15 sur dataset tickets-2026Q1 (fige)
- Historique  : v1.0 (acc 0.88) | v1.1 (acc 0.89) | v1.2 (acc 0.91, champion)
- Version stable de repli (rollback) : v1.1

## Qualite (jeu de controle fige)
- Jeu de controle : controle-incidents-v1 (500 exemples etiquetes, fige)
- Accuracy champion (v1.2) : 0.91
- F1 par classe : reseau 0.93 | applicatif 0.90 | base 0.88
- Lecture : classes a peu pres equilibrees -> accuracy lisible ici.
  (Si desequilibre, se fier au F1 par classe, pas a l'accuracy globale.)

## Indicateurs de drift
### Drift entree (data drift) — SANS etiquettes
- Signal : ecart de distribution des categories d'entree (entrainement vs 7 derniers jours)
- Seuil  : alerte si l'ecart depasse 15% sur une categorie
- Exemple : reseau passe de 30% (entrainement) a 55% (recent) -> alerte data drift

### Drift qualite (concept drift / degradation) — AVEC etiquettes
- Signal : accuracy sur echantillon recent etiquete (verite terrain)
- Seuil  : alerte si accuracy < 0.85
- Note   : necessite des etiquettes recentes ; sans elles, on ne mesure que le drift entree.

## Regle de decision
| Situation | Indicateur | Action |
|-----------|-----------|--------|
| Distribution des entrees derive | ecart > 15% | Investiguer + planifier re-entrainement |
| Qualite degrade en prod | accuracy recente < 0.85 | Re-entrainement sur donnees recentes |
| Nouvelle version moins bonne | v(n+1) < v(n) sur controle | ROLLBACK : @champion -> version stable (v1.1) |

## Tracabilite
Toute bascule de version (deploiement / rollback) est tracee : qui / quand / pourquoi.

## Perimetre
Ops uniquement : versionner, monitorer, definir des seuils simples, rollback.
Hors perimetre : optimisation de modele, tuning d'hyperparametres, data science.
