<!-- Jour 3 - TP 3.3 | enonce : cours/jour3/06-tp33-politique-usage-ia.md | corrige source : cours/jour3/corriges/corrige-06-tp33-politique-usage-ia.md -->

# Politique d'usage IA — equipe (projet SemiShop)

Objet : encadrer l'usage des assistants IA (IDE, CLI, chat) sur le projet, de
maniere a en tirer parti sans exposer de donnees sensibles ni outrepasser les
controles. Cette politique complete les rules du depot (generation d'artefacts)
au niveau organisationnel (qui a le droit d'envoyer quoi, ou).

## 1. Donnees autorisees

Peuvent etre soumises a un outil IA autorise :
- Code non sensible et composants internes non couverts par un NDA.
- Documentation publique, README, squelettes de manifests et de pipelines.
- Logs et donnees anonymisees ou pseudonymisees (IP, emails, identifiants retires).
- Messages d'erreur et stack traces nettoyes de toute donnee personnelle ou secret.

## 2. Donnees interdites

Ne doivent jamais etre soumises a un SaaS public non maitrise :
- Tout secret : mot de passe, token, cle API, kubeconfig, certificat, chaine de
  connexion.
- Donnees a caractere personnel non anonymisees (RGPD) : nom, email, IP liee a
  une personne, identifiant de session — en particulier les donnees clients
  de la plateforme e-commerce (commandes, adresses) presentes dans logs et tickets.
- Code proprietaire de la plateforme SemiShop ou propriete intellectuelle protegee.
- Configurations revelant la topologie de production sensible (hosts, secrets
  d'infrastructure).

En cas de doute sur la sensibilite d'une donnee, la traiter comme interdite
jusqu'a confirmation.

## 3. Validation

- Toute action a faible impact et reversible (brouillon, generation de squelette,
  proposition de PromQL, explication) peut etre executee directement par
  l'auteur, sous sa responsabilite.
- Toute action sensible (application en production, suppression, manipulation de
  secrets, modification d'acces) exige :
  1. un passage par les gates deterministes existants (tests, Trivy, Gitleaks,
     politiques de merge) qui restent decisionnaires et bloquants ;
  2. une validation humaine explicite par un membre habilite (lead/owner) avant
     execution.
- Principe : l'IA propose, le gate deterministe controle la conformite technique,
  l'humain juge l'opportunite et decide.

## 4. Tracabilite

- Les prompts et les decisions structurantes (choix d'architecture, correctifs
  sensibles) sont journalises.
- Pour toute action sensible executee : trace qui / quoi / quand.
- Les donnees sensibles ne transitent que par l'endpoint souverain (NeoGen), ce
  qui permet la journalisation sans exfiltration vers un tiers.
- Les erreurs notables de l'assistant sont capitalisees en rule (cf. J2,
  docs/decisions.md).

## 5. Shadow AI

- Interdiction des usages a risque : aucune donnee interdite (section 2) dans un
  outil IA non valide par l'equipe.
- Alternative officielle : liste d'outils IA autorises + endpoint souverain
  (NeoGen) pour les donnees sensibles, au moins aussi pratique que les outils
  grand public, afin de ne pas pousser les usages dans l'ombre.
- Voie de remontee : tout membre peut signaler un besoin non couvert (un cas
  d'usage pour lequel aucun outil autorise ne convient) sans sanction, afin
  d'etendre la liste plutot que de contourner la politique.

## 6. Coherence avec les rules

Cette politique est alignee avec rules/devops-baseline.md :
- la rule interdit deja les secrets en clair dans les artefacts generes ; la
  politique etend l'interdiction a l'envoi de secrets en entree d'un outil IA ;
- la rule exige la validation/les tests ; la politique precise qui valide les
  actions sensibles.
Aucune contradiction relevee. Decision tracee dans docs/decisions.md.
