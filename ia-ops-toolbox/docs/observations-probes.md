<!-- Jour 7 - TP 7.1 | enonce : cours/jour7/04-tp71-probes-kubernetes.md | corrige source : cours/jour7/corriges/corrige-04-tp71-probes-kubernetes.md -->

# Observations - probes Kubernetes (inventory, SemiShop)
- readiness cassee (path /ready, 404) -> nouveau pod jamais Ready (0/1), absent des
  EndpointSlices (ready: false), RESTARTS=0 ; les anciens pods continuent de servir.
- liveness cassee (path /dead) -> apres ~60 s (3 x 20 s), kubelet tue et redemarre le
  conteneur, RESTARTS=1, event "Liveness probe failed" ; en laissant durer : CrashLoopBackOff.
- startup cassee (path /dead, budget 15 s) -> conteneur tue avant d'etre Ready ; SEULS des
  events "Startup probe failed" (liveness et readiness suspendues, preuve par les events).
- limite identifiee : /health est statique (ne verifie pas inventory_db) -> la readiness ne
  detecte pas une base morte ; couvert par l'alerte HighErrorRate du TP 7.2.
