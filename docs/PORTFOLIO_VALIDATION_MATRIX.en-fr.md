# Portfolio Validation and Evidence Matrix | EN / FR

**Snapshot date:** 28 December 2026  
**Scope:** the current `main` branch of all 20 laboratories.

This page helps reviewers distinguish executable engineering work, automated checks, analytical deliverables and integrations that still require an authorised environment. A green repository workflow is evidence of the checks defined in that workflow; it is not proof of production deployment or enterprise control effectiveness.

## English

### Portfolio-level verification

| Verification item | Observed result | What it establishes |
|---|---|---|
| Main-branch integration | All 20 repositories are on `main`; the hardening changes and the Lab 19 and Lab 20 initial implementations are published | The portfolio is browsable from the default branch |
| Repository Quality workflow | Successful latest push-triggered run on the current `main` commit in all 20 repositories, checked 28 Dec 2026. | The checks implemented in each repository's workflow passed for that commit |
| Lab 4 dedicated pipeline | Successful Secure DevSecOps Pipeline run | Seeded SAST findings were verified; secure image build, health smoke test and configured Trivy scan completed for that run |
| Lab 11 container check | Workflow includes image build and local Modbus/TCP listener smoke test | The simulator container starts and accepts a local TCP connection in CI; this is not a test against a real PLC |
| Lab 17 container check | Workflow includes image build and HTTP health smoke test | The sample container starts and its health endpoint responds in CI |
| Lab 2 Terraform check | Workflow runs format check, backend-free initialization and Terraform validation | Terraform configuration is syntactically and structurally accepted by the selected provider/toolchain; no AWS resources were deployed |

### Laboratory evidence map

| Lab | Primary practical artefact | Validation visible in repository | Boundary / not claimed |
|---|---|---|---|
| 1 : NIS2 / DORA risk | Python compliance-gap scanner; synthetic Terraform-state fixture; YAML risk register | Unit tests and repository workflow | Synthetic state analysis, not a live AWS account scan or legal compliance opinion |
| 2 : Cloud landing zone | AWS Terraform baseline for logging, storage, GuardDuty and account identity controls | Terraform fmt, init and validate in CI | No cloud apply, live account hardening or cost verification |
| 3 : Detection and response | Wazuh Compose deployment assets, detection rules, incident reporting and SOAR reference playbook | Compose configuration validation, Python tests and repository checks | No verified Wazuh runtime or live SOAR integrations; playbook is a reference specification, not an executing automation |
| 4 : DevSecOps | Intentionally vulnerable SAST fixture, separate secure Flask example and multi-stage container | Expected Semgrep findings asserted; secure image built, health-tested and scanned by Trivy in CI | Vulnerable fixture is for isolated training only; secure example is not a production identity service |
| 5 : Zero Trust / IAM | Keycloak privilege-conflict scanner and Terraform IAM configuration | Python tests, static checks and repository workflow | No live Keycloak tenant assessment or production identity integration |
| 6 : Threat intelligence | IOC validation and MISP event-ingestion client; pinned local MISP Compose stack | Python tests, Compose configuration validation and repository workflow | No verified live MISP event ingestion; API integration requires an authorised MISP instance and credentials |
| 7 : ISO 27001 audit | Audit plan, checklist, evidence sampling, findings and corrective-action artefacts | Governance-control and repository-contract tests | Demonstration audit pack; not an accredited certification audit or an audit of a real organisation |
| 8 : Vulnerability management | Sample penetration-test register and remediation-tracking artefacts | Remediation-tracker and repository-contract tests | Sample dataset; not the output of an authorised live penetration test |
| 9 : Enterprise architecture | Business capability map, security reference architecture and architecture-board artefacts | Governance-control and repository-contract tests | Architecture design artefacts; not a deployed enterprise architecture |
| 10 : Cyber diplomacy | Technical attribution assessment, confidence framing and diplomatic/legal response artefacts | Governance-control and repository-contract tests | Analytical case study; not an official attribution or government assessment |
| 11 : OT / ICS security | Safe Modbus/TCP PLC simulator and hardened container configuration | Python tests plus CI container build and local TCP smoke test | Simulator only; no connection to operational OT, safety instrumented systems or a physical PLC |
| 12 : International expansion | PESTEL / Five Forces, SWOT-TOWS, risk matrix and governance roadmap | Governance-control and repository-contract tests | Structured strategy case study; not a market-entry mandate or verified commercial forecast |
| 13 : Privacy governance | ROPA, DPIA method, processor-breach escalation and cross-border transfer artefacts | Governance-control and repository-contract tests | Illustrative governance pack; not legal advice or a real controller/processor assessment |
| 14 : IT governance / programmes | Programme charter, steering, PMI, M&A cyber checklist, budget and vendor-governance artefacts | Governance-control and repository-contract tests | Management toolkit and case study; no live programme delivery is claimed |
| 15 : Algorithmic governance | Deterministic rule-based risk classification, vendor assessment and governance safeguards | Governance-control and repository-contract tests | Deterministic rules only |
| 16 : Cloud security posture | Security Hub finding parser and guarded S3 public-access remediation handler | Python tests and repository workflow | Single-account guardrail; no live AWS remediation or cross-account role integration is claimed |
| 17 : Software supply chain | Sample container, SBOM generation and vulnerability-scanning scripts | Python tests, static checks, container build and HTTP health smoke test in CI | Local sample pipeline; no claim of an organisation-wide signed provenance service or production release attestation |
| 18 : Crisis management | Crisis command structure, executive briefing, supplier escalation and communications artefacts | Governance-control and repository-contract tests | Documented exercise design; no real crisis exercise or recovery-time achievement is claimed |
| 19 : M&A and corporate development | Target screening, DCF valuation and sensitivity, due diligence evidence register, deal gates, integration readiness and synergy tracking | 18/18 unit tests, Python compilation, integrated synthetic transaction case and content policy passed in GitHub Actions | Synthetic transaction case; no real target, transaction, valuation opinion or investment recommendation |
| 20 : Geopolitical and country risk | Inherent and residual country-risk assessment, evidence coverage, scenario validation and early-warning indicators | 15/15 unit tests, Python compilation, integrated synthetic country-risk case and content policy passed in GitHub Actions | Synthetic country case; no live intelligence collection, sanctions clearance, field validation or country forecast |

### How to review the two professional tracks

**Security engineering and technical operations:** start with Labs 2, 3, 4, 5, 6, 11, 16 and 17. Lab 1 and Lab 8 show how technical findings feed risk treatment and remediation governance. Lab 19 adds the technology and cyber due diligence workstream to a transaction.

**Digital governance, risk and international management:** start with Labs 1, 7, 9, 12, 13, 14, 18, 19 and 20. Labs 2, 3, 10, 11, 15, 16 and 17 show how governance decisions connect to architecture, operational evidence, suppliers and resilience.

The strongest cross-track reading sequence is **Lab 1, followed by Lab 2, Lab 3, Lab 14 and Lab 18**: risk and obligations, architecture and controls, operational detection, programme accountability, and crisis/recovery governance.

### Evidence standard

Use these labels when describing portfolio work:

- **Documented design:** the architecture, method, control rationale or procedure is described.
- **Automated validation:** a repository workflow or test passed for a stated commit.
- **Local runtime validation:** a service or container was started and tested in a controlled CI/local environment.
- **External integration validation:** a real provider or third-party integration was tested with authorised access.
- **Operational exercise:** people, decision rights, communications and recovery steps were exercised and evidenced.
- **Production assurance:** deployment and control effectiveness were assessed in an authorised production environment.

A repository can have strong technical design and automated checks without having external-integration, operational-exercise or production evidence. Those are separate assurance activities.

---

## Français

### Vérification à l'échelle du portefeuille

| Élément vérifié | Résultat observé | Ce que cela établit |
|---|---|---|
| Intégration sur la branche principale | Les 20 dépôts sont sur `main` ; les travaux de durcissement et les premières implémentations des Labs 19 et 20 sont publiés | Le portefeuille est consultable depuis la branche par défaut |
| Workflow Repository Quality | Dernière exécution déclenchée par push réussie sur le commit `main` courant dans les 20 dépôts, vérifiée le 28 décembre 2026. | Les contrôles définis dans chaque workflow ont réussi pour ce commit |
| Pipeline dédié du Lab 4 | Exécution Secure DevSecOps Pipeline réussie | Les détections SAST attendues ont été vérifiées ; l'image sécurisée, son test de santé et le scan Trivy configuré ont été exécutés |
| Contrôle conteneur du Lab 11 | Le workflow construit l'image et teste l'écoute TCP Modbus locale | Le conteneur du simulateur démarre et accepte une connexion TCP locale en CI ; il ne s'agit pas d'un test sur un véritable automate |
| Contrôle conteneur du Lab 17 | Le workflow construit l'image et teste le point de santé HTTP | Le conteneur d'exemple démarre et son point de santé répond en CI |
| Contrôle Terraform du Lab 2 | Le workflow exécute le contrôle de format, l'initialisation sans backend et la validation Terraform | La configuration Terraform est acceptée par l'outillage et le fournisseur sélectionnés ; aucune ressource AWS n'a été déployée |

### Cartographie des preuves par laboratoire

| Lab | Principal artefact pratique | Validation visible dans le dépôt | Limite / affirmation non revendiquée |
|---|---|---|---|
| 1 : Risques NIS2 / DORA | Scanner Python d'écarts de conformité ; fixture Terraform synthétique ; registre des risques YAML | Tests unitaires et workflow du dépôt | Analyse d'un état synthétique, pas d'un compte AWS réel ni d'un avis de conformité juridique |
| 2 : Landing zone cloud | Référentiel Terraform AWS pour la journalisation, le stockage, GuardDuty et les contrôles d'identité du compte | Contrôles Terraform fmt, init et validate en CI | Aucun déploiement cloud, durcissement de compte réel ou contrôle des coûts réels |
| 3 : Détection et réponse | Ressources de déploiement Wazuh Compose, règles de détection, reporting d'incidents et playbook SOAR de référence | Validation de configuration Compose, tests Python et contrôles du dépôt | Aucun runtime Wazuh ni connecteur SOAR réel vérifié ; le playbook est une spécification de référence, pas une automatisation exécutée |
| 4 : DevSecOps | Fixture SAST volontairement vulnérable, exemple Flask sécurisé séparé et conteneur multi-stage | Détections Semgrep attendues vérifiées ; image sécurisée construite, testée et scannée par Trivy en CI | La fixture vulnérable est réservée à une formation isolée ; l'exemple sécurisé n'est pas un service d'identité de production |
| 5 : Zero Trust / IAM | Scanner de conflits de privilèges Keycloak et configuration Terraform IAM | Tests Python, contrôles statiques et workflow du dépôt | Aucune évaluation d'un tenant Keycloak réel ni intégration d'identité de production |
| 6 : Renseignement sur les menaces | Validation d'IOC et client d'ingestion d'événements MISP ; stack MISP locale Compose épinglée | Tests Python, validation Compose et workflow du dépôt | Aucune ingestion réelle MISP vérifiée ; l'intégration API nécessite une instance MISP autorisée et des identifiants |
| 7 : Audit ISO 27001 | Plan d'audit, checklist, échantillonnage des preuves, constats et actions correctives | Tests de contrôles de gouvernance et de contrat du dépôt | Dossier d'audit de démonstration ; ce n'est ni un audit de certification accrédité ni l'audit d'une organisation réelle |
| 8 : Gestion des vulnérabilités | Exemple de registre de test d'intrusion et artefacts de suivi de remédiation | Tests du suivi de remédiation et du contrat du dépôt | Jeu de données d'exemple ; aucun résultat de test d'intrusion réel et autorisé n'est revendiqué |
| 9 : Architecture d'entreprise | Cartographie des capacités métier, architecture de référence de sécurité et artefacts de comité d'architecture | Tests de contrôles de gouvernance et de contrat du dépôt | Artefacts de conception ; aucune architecture d'entreprise déployée n'est revendiquée |
| 10 : Cyberdiplomatie | Évaluation d'attribution technique, qualification du niveau de confiance et artefacts de réponse diplomatique/juridique | Tests de contrôles de gouvernance et de contrat du dépôt | Étude de cas analytique ; aucune attribution officielle ni évaluation gouvernementale |
| 11 : Sécurité OT / ICS | Simulateur PLC Modbus/TCP sûr et configuration de conteneur durcie | Tests Python et construction du conteneur avec test TCP local en CI | Simulateur uniquement ; aucune connexion à un environnement OT opérationnel, système instrumenté de sécurité ou automate physique |
| 12 : Expansion internationale | PESTEL / cinq forces, SWOT-TOWS, matrice des risques et feuille de route de gouvernance | Tests de contrôles de gouvernance et de contrat du dépôt | Étude de stratégie structurée ; aucun mandat d'entrée sur un marché ni prévision commerciale vérifiée |
| 13 : Gouvernance de la vie privée | Registre des traitements, méthode AIPD, escalade des violations par les sous-traitants et transferts transfrontaliers | Tests de contrôles de gouvernance et de contrat du dépôt | Dossier de gouvernance illustratif ; ce n'est ni un conseil juridique ni une évaluation réelle responsable/sous-traitant |
| 14 : Gouvernance IT / programmes | Charte de programme, comité de pilotage, intégration post-fusion, checklist cyber M&A, budget et gouvernance fournisseurs | Tests de contrôles de gouvernance et de contrat du dépôt | Boîte à outils et étude de cas ; aucune réalisation de programme réel n'est revendiquée |
| 15 : Gouvernance algorithmique | Classification déterministe fondée sur des règles, évaluation fournisseur et garanties de gouvernance | Tests de contrôles de gouvernance et de contrat du dépôt | Règles déterministes uniquement  |
| 16 : Posture de sécurité cloud | Analyseur de constats Security Hub et gestionnaire encadré de remédiation de l'accès public S3 | Tests Python et workflow du dépôt | Garde-fou mono-compte ; aucune remédiation AWS réelle ni intégration de rôles multi-comptes revendiquée |
| 17 : Chaîne d'approvisionnement logicielle | Conteneur d'exemple, génération SBOM et scripts d'analyse des vulnérabilités | Tests Python, contrôles statiques, construction du conteneur et test de santé HTTP en CI | Pipeline local d'exemple ; aucun service de provenance signé à l'échelle d'une organisation ni attestation de mise en production |
| 18 : Gestion de crise | Structure de commandement, briefing exécutif, escalade fournisseur et artefacts de communication | Tests de contrôles de gouvernance et de contrat du dépôt | Conception d'exercice documentée ; aucun exercice de crise réel ni objectif de reprise atteint n'est revendiqué |
| 19 : M&A et développement corporate | Sélection de cibles, valorisation DCF et sensibilité, registre de preuves de due diligence, contrôles de transaction, préparation de l'intégration et suivi des synergies | 18/18 tests unitaires, compilation Python, exécution du cas transactionnel synthétique et contrôle de contenu réussis dans GitHub Actions | Cas transactionnel synthétique ; aucune cible réelle, transaction, opinion de valorisation ou recommandation d'investissement |
| 20 : Géopolitique et risque pays | Évaluation du risque pays inhérent et résiduel, couverture des preuves, validation de scénarios et indicateurs d'alerte précoce | 15/15 tests unitaires, compilation Python, exécution du cas pays synthétique et contrôle de contenu réussis dans GitHub Actions | Cas pays synthétique ; aucune collecte de renseignement en temps réel, validation de sanctions, étude de terrain ou prévision pays |

### Parcours de lecture des deux axes professionnels

**Ingénierie de sécurité et opérations techniques :** commencer par les Labs 2, 3, 4, 5, 6, 11, 16 et 17. Les Labs 1 et 8 montrent comment les constats techniques alimentent le traitement des risques et la gouvernance des remédiations. Le Lab 19 ajoute le volet technologique et cyber de la due diligence transactionnelle.

**Gouvernance numérique, risques et management international :** commencer par les Labs 1, 7, 9, 12, 13, 14, 18, 19 et 20. Les Labs 2, 3, 10, 11, 15, 16 et 17 montrent le lien entre décisions de gouvernance, architecture, preuves opérationnelles, fournisseurs et résilience.

La séquence transversale la plus représentative est **Lab 1, puis Lab 2, Lab 3, Lab 14 et Lab 18** : risques et obligations, architecture et contrôles, détection opérationnelle, responsabilité de programme, puis gouvernance de crise et de reprise.

### Norme de preuve

Utiliser les libellés suivants pour décrire le travail du portefeuille :

- **Conception documentée :** architecture, méthode, justification des contrôles ou procédure décrite.
- **Validation automatisée :** workflow ou test du dépôt réussi pour un commit identifié.
- **Validation en exécution locale :** service ou conteneur démarré et testé dans un environnement contrôlé CI/local.
- **Validation d'intégration externe :** fournisseur réel ou intégration tierce testés avec un accès autorisé.
- **Exercice opérationnel :** rôles, droits de décision, communications et étapes de reprise exercés et documentés.
- **Assurance en production :** déploiement et efficacité des contrôles évalués dans un environnement de production autorisé.

Un dépôt peut présenter une conception technique solide et des contrôles automatisés sans disposer de preuves d'intégration externe, d'exercice opérationnel ou de production. Il s'agit d'activités d'assurance distinctes.


## Language naming and content parity

**English:** All 20 laboratories use `.en.md` for English-only documents, `.fr.md` for French-only documents and `.en-fr.md` for genuinely bilingual documents. Each repository keeps a short bilingual `README.md` index. The full overview is stored in `README.en-fr.md` for Labs 01 to 18, and in `README.en.md` plus `README.fr.md` for Labs 19 and 20. Internal links, automated test references and quality validators were updated to the same convention. Every laboratory now has automated tests for its bilingual README index and filename suffixes. Labs 19 and 20 additionally verify that every combined bilingual specification contains English and French sections. Temporary migration files and workflows were removed after use. The full rule set is in [the bilingual naming standard](PORTFOLIO_LANGUAGE_NAMING_STANDARD.en-fr.md).

**Français :** Les 20 laboratoires utilisent `.en.md` pour les documents en anglais, `.fr.md` pour les documents en français et `.en-fr.md` pour les documents réellement bilingues. Chaque dépôt conserve un index bilingue concis dans `README.md`. La présentation complète est placée dans `README.en-fr.md` pour les laboratoires 01 à 18, et dans `README.en.md` ainsi que `README.fr.md` pour les laboratoires 19 et 20. Les liens internes, les références utilisées par les tests automatisés et les validateurs qualité suivent désormais cette même convention. Chaque laboratoire dispose de tests automatisés pour son index README bilingue et ses suffixes de nommage. Les laboratoires 19 et 20 vérifient également que chaque spécification bilingue contient des sections en anglais et en français. Les fichiers et workflows temporaires de migration ont été supprimés après utilisation. Les règles complètes figurent dans [la convention bilingue de nommage](PORTFOLIO_LANGUAGE_NAMING_STANDARD.en-fr.md).
