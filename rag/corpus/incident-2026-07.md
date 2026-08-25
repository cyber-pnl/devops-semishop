<!-- Jour 4 - TP 4.2 | enonce : cours/jour4/05-tp02-corpus-exploitation.md | corrige source : cours/jour4/corriges/corrige-05-tp02-corpus-exploitation.md -->

# Incident - 2026-07-16 - rafale de reservations sur inventory
date: 2026-07-16

## Symptome
Part des reservations refusees montee a 40 % en 10 minutes ; p95 a 1,1 s ;
taux 5xx a 6 %. Alerte HighErrorRate declenchee a 14:32.

## Contexte
Campagne commerciale sur un produit phare : rafale de reservations
concurrentes sur le meme produit, stock disponible epuise en minutes.

## Cause identifiee
Stock insuffisant face a la demande (refus 409 en masse) et saturation CPU
du conteneur inventory sous la rafale ; timeouts vers inventory_db.

## Action corrective
Reapprovisionnement du stock (upsert admin) apres validation, et augmentation
temporaire des ressources du conteneur. p95 repassee sous 300 ms en 5 minutes.

## Lecon retenue
Suivre la part de refus (semishop_stock_reservations_total{resultat="refusee"})
comme signal avance : elle monte AVANT la latence. Prevoir une marge de stock
et de capacite pour les campagnes annoncees.
