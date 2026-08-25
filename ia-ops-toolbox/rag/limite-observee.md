<!-- Jour 4 - TP 4.3 | enonce : cours/jour4/06-tp03-rag-local-alerte.md -->

# Limite observee - RAG inventory
date: 2026-08-15

## Manipulation
Retrait de la section "Verifications" du runbook latence-elevee.md, reindexation.

## Observation
La reponse a l'alerte perd la procedure de verification ordonnee. Sans le chunk
correspondant, le retrieval ne ramene plus l'etape ; le LLM ne cite plus la source
pour les verifications et devient generique.

## Lecon
Un runbook incomplet ou obsolete degrade directement le diagnostic. La qualite du RAG
est plafonnee par la qualite et la fraicheur du corpus (cf. limites du module 04).
Contre-mesure : dater les documents, processus de mise a jour, et traiter
"le corpus ne couvre pas ce cas" comme une reponse valide (anti-surconfiance).
