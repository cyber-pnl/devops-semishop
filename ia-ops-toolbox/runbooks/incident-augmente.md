<!-- Jour 9 - TP 9.1 | enonce : cours/jour9/03-tp01-incident-runbook-rag.md | corrige source : cours/jour9/corriges/corrige-03-tp01-incident-runbook-rag.md | Progression : runbook augmente APRES l incident (etape 4) - la limite RAG constatee et la verification "limite CPU changee ?" viennent du vecu de l incident I-CPU -->

# Runbook augmente — latence elevee service inventory

## Symptome
p95 > 800 ms pendant > 5 min ; alerte HighLatency firing.

## Verifications (collecte MCP read-only, namespace fil-rouge)
1. kubectl top pod         -> CPU sature ? (seuil observe : ~95% de la limite = sature)
2. kubectl get events      -> OOMKilled ? (si oui : probleme memoire, pas CPU)
3. kubectl get pods        -> restarts ? trafic anormal ?
4. logs recents            -> erreurs applicatives / dependance lente (inventory_db) ?
5. limits du deployment    -> la limite CPU a-t-elle change recemment ? (cause du lab)

## Diagnostic (RAG)
Croiser le contexte collecte avec ce runbook. CPU sature + pas d'OOM => sous-dimensionnement.

## Action (apres VALIDATION HUMAINE)
kubectl -n fil-rouge scale deployment/inventory --replicas=4   # reversible (4 -> 2)

## Limite connue
Si la cause reelle est une dependance lente (inventory_db, appel externe), le scaling
ne resout pas. Verifier la sante des dependances avant de conclure au sous-dimensionnement.

## GitOps
Sous Argo CD selfHeal, le scale manuel est une mesure d'urgence : porter le nouveau
nombre de replicas dans Git pour le perenniser, sinon selfHeal le ramene a l'etat declare.

## Sources
rag/corpus/latence-elevee.md ; metrique http_server_request_duration_seconds ;
dashboard SemiShop (Grafana du lab).
