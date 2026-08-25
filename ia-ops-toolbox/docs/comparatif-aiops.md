<!-- Jour 7 - TP 7.3 | enonce : cours/jour7/06-tp73-comparatif-aiops.md | corrige source : cours/jour7/corriges/corrige-06-tp73-comparatif-aiops.md -->

## Conclusion
Le socle open source et les plateformes du marche ne s'excluent pas. La decision depend du contexte :

- SI la souverainete des donnees est imposee (donnees sensibles, contrainte reglementaire)
  ET l'equipe sait assembler/maintenir le socle
  ET les incidents restent simples (peu de dependances, runbooks en place),
  ALORS le socle OSS (Prometheus/Grafana/Loki/Tempo/OTel) + une chaine IA source (TP 7.2) SUFFIT.

- SI le systeme est complexe (nombreuses dependances, cause rarement evidente)
  OU le volume d'alertes est eleve (besoin de clustering/reduction du bruit a grande echelle)
  OU l'equipe est trop petite pour maintenir le socle,
  ALORS une plateforme du marche apporte un GAIN REEL (analyse causale automatique, correlation ML,
  assistant integre), au prix de la souverainete et d'une licence a l'usage.

Sur l'incident reel I-5XX du fil rouge (1 cause - la base PostgreSQL partagee de SemiShop -,
1 runbook, panne reproductible par docker compose stop/start postgres),
le socle OSS a diagnostique correctement : le gain plateforme y aurait ete marginal.
Recommandation de cadrage : conserver le socle OSS pour la collecte, les dashboards et l'alerting ;
evaluer une plateforme uniquement si le profil d'incidents du fil rouge bascule vers la complexite
et l'echelle (a reevaluer dans 6 mois selon le volume d'alertes reel).
