<!-- Jour 3 - TP 3.1 | enonce : cours/jour3/03-tp31-note-cadrage-client.md | corrige source : cours/jour3/corriges/corrige-03-tp31-note-cadrage-client.md -->

# Note de cadrage — SemiShop

## 1. Comprehension du besoin

SemiShop (e-commerce, ~120 personnes) exprime une envie ("moderniser le DevOps,
mettre de l'IA"). Sa plateforme de vente tourne en microservices polyglottes
(catalogue, commandes, panier, paiement...) sur AWS. Le besoin reel, deduit
du contexte, est triple :
- reduire le temps d'autonomisation des nouveaux arrivants (cause : dette
  documentaire, deploiements peu formalises) ;
- fiabiliser les deploiements avant le pic des soldes a 3 mois (un incident
  de deploiement pendant le pic = perte directe de chiffre d'affaires) ;
- encadrer un usage IA deja present (ChatGPT utilise hors cadre, alors que
  logs et tickets portent des donnees clients).

Perimetre : cadrage de la trajectoire DevOps + IA, securisation de l'usage IA,
premiere brique de valeur livrable avant le pic des soldes.
Hors-perimetre : refonte applicative des microservices, migration cloud
complete, formation generale DevOps non liee au fil rouge.

## 2. Hypotheses et contraintes

- [Contrainte] Cloud AWS (perimetre exact a confirmer : EKS ? compte ? droits ? regions ?).
- [Contrainte] Pic des soldes a 3 mois : date butoir non negociable, gel des
  changements probable pendant le pic.
- [Hypothese] Maturite deploiement faible (niveau 1-2 : "deploiements manuels").
- [Hypothese] Dette documentaire significative impactant tout futur RAG.
- [Hypothese] Les logs et tickets contiennent des donnees clients (emails,
  adresses, commandes) — a confirmer, tres probable en e-commerce.
- [Contrainte] Shadow AI deja en place (ChatGPT) : risque d'exfiltration actif.
- [Contrainte reglementaire] RGPD applicable aux donnees clients de la plateforme.

## 3. Options (minimale / cible / trajectoire)

| Option | Description | Effort | Prerequis | Risques |
|--------|-------------|--------|-----------|---------|
| Minimale | Politique d'usage IA + corpus runbooks minimal + RAG local interrogeable a la demande (pas d'agent, pas d'ecriture) | S | Remise a niveau doc minimale ; endpoint IA autorise | Couverture partielle ; pas d'automatisation du diagnostic |
| Cible | Chaine IA Ops complete : CI/CD avec gates, GitOps Argo CD, observabilite, chaine agentique supervisee (MCP lecture, RAG, action validee), endpoint souverain | L | Maturite CI/CD relevee ; cluster ; doc a jour ; GPU pour NeoGen | Rupture, delai > 3 mois, cout, conduite du changement |
| Trajectoire | Etape 1 : politique IA + runbooks + RAG (=minimale). Etape 2 : enrichissement des alertes par RAG. Etape 3 : proposition d'action sous validation humaine + GitOps | M (etale) | Idem minimale au depart ; montee progressive | Necessite un engagement dans la duree |

## 4. Risques et mitigations

| Risque | Impact | Mitigation |
|--------|--------|-----------|
| Shadow AI (ChatGPT) | Exfiltration de code proprietaire / donnees clients | Politique d'usage IA + endpoint souverain (NeoGen) pour donnees sensibles |
| Dette documentaire | RAG/diagnostic peu fiables, fausse confiance | Chantier runbooks/metriques en etape 1 ; pas de RAG avant doc minimale |
| Pic des soldes a 3 mois | Deploiement rate pendant le pic = perte de CA | Demarrer par la minimale, livrable et stabilisee avant le pic ; gel pendant |
| Cloud flou ("AWS") | Proposition incompatible avec les droits reels | Question de qualification bloquante avant chiffrage |
| Donnees clients (logs/tickets) | Non-conformite RGPD | Anonymisation avant tout envoi ; base legale ; minimisation |

## 5. Recommandation

Recommandation : **trajectoire**, en demarrant par la **minimale** comme preuve
de valeur livrable et stabilisee avant le pic des soldes.
Arguments rattaches au contexte SemiShop :
- le pic des soldes interdit de viser la cible d'emblee (gel des changements
  pendant le pic, pas de chantier lourd en cours a ce moment-la) ;
- la dette documentaire impose de construire le socle (runbooks) avant le RAG ;
- le Shadow AI exige une politique d'usage IA des l'etape 1 (urgent : des
  donnees clients circulent deja potentiellement vers ChatGPT) ;
- la trajectoire reste reversible : chaque palier livre de la valeur sans
  engager irreversiblement.
Sensibilite : si le pic des soldes etait absorbable sans gel ET la maturite
plus haute que supposee, la cible deviendrait atteignable plus tot.

## 6. Gouvernance IA

Autorise : code non sensible, documentation publique, generation de squelettes,
diagnostic sur donnees anonymisees.
Interdit en SaaS public : secrets, donnees clients non anonymisees, code
proprietaire de la plateforme.
Validation : toute action de production passe par revue humaine + gate
deterministe (tests, scans). L'IA propose, l'humain decide.
Tracabilite : prompts et decisions structurantes journalises ; endpoint
souverain (NeoGen) pour les donnees sensibles.
(Politique detaillee : voir TP 3.3.)
