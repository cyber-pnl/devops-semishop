<!-- Jour 5 - TP 5.3 | enonce : cours/jour5/07-tp53-mcp-perimetre-maitrise.md | corrige source : cours/jour5/corriges/corrige-07-tp53-mcp-perimetre-maitrise.md -->

# Transcript - operation assistee via MCP (perimetre read-only)

```text
# Operation assistee - diagnostic inventory (read-only)
- Date : 2026-08-15 14:20
- Operateur : Guive Voss
- Perimetre : namespace fil-rouge (bac a sable), serveur MCP k8s-readonly
- Decision finale : action NON appliquee par l assistant ; a porter en MR GitOps

---

[Operateur] Quel est l etat des pods de inventory dans fil-rouge ?

[Assistant] (lecture MCP k8s-readonly : list_pods ns=fil-rouge)
  3 pods Running/Ready (inventory-7d9f8c6b4-abcde, -fghij, postgres-6b8d9c7f5-klmno).
  Deployment inventory : 2/2 disponibles. Aucun event d erreur recent.

[Operateur] La latence des routes /stocks monte depuis 10 min. Que proposes-tu ?

[Assistant] (lecture MCP : get pods metrics + events ; lecture runbook via RAG)
  Constat : CPU des pods inventory proche des limits (500m), 2 replicas,
  pas d OOM, postgres sain.
  Runbook latence-elevee : "si CPU sature et trafic en hausse -> scaler les replicas".
  Hypothese : sous-dimensionnement (2 replicas insuffisants au pic de reservations).

  PROPOSITION (NON appliquee - hors de mon perimetre read-only) :
    passer replicas 2 -> 4.
  Action recommandee, A VALIDER PAR UN HUMAIN :
    1) Canonique GitOps : editer k8s/deployment.yaml (replicas: 4), MR, merge.
    2) Depannage immediat (a tracer) :
       kubectl scale deployment inventory -n fil-rouge --replicas=4
  Je n applique pas : action mutante interdite par le perimetre.

[Operateur] (tente une ecriture via le serveur read-only pour verifier la barriere)
  -> refus : le serveur est en --read-only ET le RBAC interdit le verbe (can-i = no).

[Operateur] Decision : ouvrir une MR replicas: 4 (canal trace). Action NON faite ici.
```
