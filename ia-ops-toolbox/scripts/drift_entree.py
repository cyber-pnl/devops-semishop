# Jour 9 - TP 9.2 | enonce : cours/jour9/05-tp02-classifieur-incidents-drift.md (etape 3)
# corrige source : cours/jour9/corriges/corrige-05-tp02-classifieur-incidents-drift.md
# Sortie attendue (testee) : "ALERTE data drift sur reseau: ecart 25%"
#
# drift_entree.py - detection simple de data drift (sans etiquettes)
# Compare la distribution des categories d'alertes : entrainement vs 7 derniers jours.
from collections import Counter

def distribution(labels):
    n = len(labels)
    return {k: v / n for k, v in Counter(labels).items()}

# Echantillon d'entrainement : 12 reseau, 14 applicatif, 14 base (40 alertes)
train = ["reseau"] * 12 + ["applicatif"] * 14 + ["base"] * 14
# 7 derniers jours : 22 reseau, 9 applicatif, 9 base (40 alertes) -> le reseau explose
recent = ["reseau"] * 22 + ["applicatif"] * 9 + ["base"] * 9

ref = distribution(train)
cur = distribution(recent)

for cat in ref:
    ecart = abs(cur.get(cat, 0) - ref[cat])
    if ecart > 0.15:  # seuil Ops : alerte au-dela de 15 points
        print(f"ALERTE data drift sur {cat}: ecart {ecart:.0%}")
