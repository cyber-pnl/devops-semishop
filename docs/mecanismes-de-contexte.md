<!-- Jour 4 - TP 4.3 | enonce : cours/jour4/06-tp03-rag-local-alerte.md | corrige source : cours/jour4/corriges/corrige-06-tp03-rag-local-alerte.md -->

# Mecanismes de contexte - comparaison observee
date: 2026-08-15

## Protocole
Meme question ("Alerte HighErrorRate sur inventory, p95 elevee. Que verifier ?")
posee deux fois au meme modele : (a) chaine RAG top-4 sur Qdrant, (b) les 4
documents du corpus colles integralement au contexte.

## Observation
- Qualite : reponses comparables sur ce corpus de 4 documents courts ;
  la procedure du runbook est correcte dans les deux cas.
- Cout : contexte direct ~8x plus de caracteres envoyes par question
  (tout le corpus a chaque appel, contre 4 chunks cibles).
- Fraicheur : contexte direct toujours a jour (on colle la version du jour) ;
  le RAG exige une reindexation apres chaque modification.
- Tracabilite : le RAG pointe la section exacte (chunk + source) ;
  le contexte direct cite le document entier, sans ciblage.

## Grille d'arbitrage (adaptee du cours 04)
| Mecanisme | Quand il gagne | Ce qu'il coute |
|-----------|----------------|----------------|
| Contexte direct (doc collee) | Corpus petit et stable, reponse immediate | Tokens a chaque appel, dilution si ca grossit |
| Doc courte dans le depot | Conventions d'equipe versionnees avec le code | Discipline de maj, perimetre limite |
| Index documentaire | Retrouver la source, pas la resumer | Pas de synthese, qualite d'indexation |
| RAG | Corpus volumineux, heterogene, langage naturel | Ingestion, reindexation, latence, obsolescence |
| Memoire / contexte long | Continuite d'une session ou d'un incident | Cout par appel, pas de tracabilite documentaire |

## Regle de choix retenue
Moins de ~10 pages stables : doc courte dans le depot ou contexte direct.
Corpus d'exploitation vivant et volumineux avec exigence de sources : RAG.
Etat temps reel (cluster, metriques courantes) : MCP / requete directe (J5, J9),
jamais un mecanisme documentaire.
