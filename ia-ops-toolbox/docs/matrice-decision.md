<!-- Jour 3 - TP 3.2 | enonce : cours/jour3/05-tp32-matrice-decision.md | corrige source : cours/jour3/corriges/corrige-05-tp32-matrice-decision.md -->

# Matrice de decision — SemiShop

## 1. Criteres et poids (justifies)

- Delai (x3)          : pic des soldes a 3 mois, date butoir non negociable.
- Securite / gouv (x3): Shadow AI a cadrer, donnees clients dans les logs (RGPD).
- Cout (x2)           : e-commercant sensible au cout, mais pas critere premier.
- Reversibilite (x2)  : client prudent, veut pouvoir revenir en arriere.

Convention : echelle 1 (mauvais) a 5 (excellent), "haut = bon" sur tous
les criteres. Pour "delai", 5 = livrable vite. Pour "cout", 5 = peu couteux.

## 2. Matrice (scores par option)

| Critere (poids) | Minimale | Cible | Trajectoire |
|-----------------|----------|-------|-------------|
| Delai (x3)      | 5        | 2     | 4           |
| Securite (x3)   | 3        | 5     | 4           |
| Cout (x2)       | 5        | 2     | 3           |
| Reversibilite (x2) | 4     | 3     | 4           |
| **Total pondere** | **42** | **31** | **38**     |

## 3. Lecture et sensibilite

Lecture : la Minimale est en tete (42), la Trajectoire suit a 4 points (38),
la Cible ferme la marche (31). L'ecart Minimale/Trajectoire vient du delai
(x3) : sous la contrainte du pic des soldes, la rapidite de la Minimale pese
lourd. La Trajectoire reste la seule option qui construit vers la cible sans
sacrifier la reversibilite (4, comme la Minimale).

Sensibilite : deux variations testees.

- Securite x4 (au lieu de x3) : Minimale 15+12+10+8 = 45 ; Trajectoire
  12+16+6+8 = 42. La Minimale reste devant : classement robuste.
- Delai x1 (pic des soldes absorbe) : Minimale 5+9+10+8 = 32 ; Trajectoire
  4+12+6+8 = 30 ; Cible 2+15+4+6 = 27. L'ecart se resserre nettement :
  sans contrainte de delai, viser la Cible via la Trajectoire redevient
  pertinent.

Conclusion : classement robuste tant que le pic des soldes impose son poids
au delai ; il devient fragile si cette contrainte tombe.

## 4. Coherence avec la note de cadrage

La matrice confirme la recommandation. La note recommandait la Trajectoire en
demarrant par la Minimale ; la matrice place la Minimale en tete (42) avec la
Trajectoire juste derriere (38) : le point de depart recommande est valide par
les chiffres. Le choix de derouler ensuite la Trajectoire plutot que d'en
rester a la Minimale tient a un facteur qualitatif hors matrice : la
construction vers la cible a reversibilite egale.
