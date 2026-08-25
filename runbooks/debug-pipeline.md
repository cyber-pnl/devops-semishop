<!-- Jour 6 - TP 6.2 | enonce : cours/jour6/04-tp02-diagnostiquer-pipeline.md | corrige source : cours/jour6/corriges/corrige-04-tp02-diagnostiquer-pipeline.md -->

# Debug pipeline - 2026-08-15 (incident I1, service inventory)

## Symptome
Job `build` en echec. Derniere ligne du log :
"denied: requested access to the resource is denied" precede de
"docker push :a1b2c3d4" (le repository est absent du tag).

## Hypotheses (proposees par l'assistant, classees)
1. Variable d'image vide -> tag malforme (le tag affiche n'a pas de repo).  [la plus probable]
2. Identifiants registry manquants/incorrects (login echoue).
3. Probleme reseau transitoire vers le registry.

## Preuves (cherchees dans le log reel)
- H1 : CONFIRMEE. Le tag dans la commande est ":a1b2c3d4" -> $CI_REGISTRY_IMAGE est vide.
- H2 : INFIRMEE. La ligne "docker login" precedente retourne "Login Succeeded".
- H3 : INFIRMEE. Aucun "timeout" ni "connection refused" dans le log.

## Correctif
Cause racine = variable d'image vide. Redefinir CI_REGISTRY_IMAGE (variable protegee
du projet) -> tag complet "registry.example.com/groupe/inventory:a1b2c3d4".
Re-run : pipeline verte, image poussee et taggee correctement.

## Limite IA
L'assistant a propose en 3e position un "probleme reseau" sans aucune preuve dans
le log (pas de timeout). Hypothese non etayee, ecartee. Bon reflexe : exiger la
preuve avant d'accepter une cause.

## Resultat
Pipeline au vert apres correctif. Image "registry.example.com/groupe/inventory:a1b2c3d4"
publiee et scannee.
