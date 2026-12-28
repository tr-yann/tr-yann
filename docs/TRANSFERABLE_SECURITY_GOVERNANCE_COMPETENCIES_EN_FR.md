# Transferable Security, Governance and Resilience Competencies | EN / FR

## English

### Purpose
The 20 laboratories are designed as a connected portfolio, not 20 isolated tool demonstrations. They show how reusable security and governance capabilities can be adapted to different technologies, operating models, sectors and regulatory environments.

A framework is not a tool, a certification or a substitute for professional judgement. Framework mappings in these laboratories are scoped learning and design references. Applicability, control selection and legal interpretation must be validated for each organisation.

### 1. Cross-laboratory capability model

| Transferable capability | What can be reused across environments | Representative labs |
|---|---|---|
| Risk identification, analysis and treatment | Context, assets, threats, vulnerabilities, impact, likelihood, treatment, residual risk and acceptance | 1, 2, 8, 11, 12, 13, 16, 18, 19, 20 |
| Control design and assurance | Translate obligations and risk into control objectives, implementation evidence, testing and remediation | 1, 2, 4, 7, 9, 13, 14, 17, 19, 20 |
| Identity and access governance | Identity lifecycle, least privilege, segregation of duties, privileged access, service identities and periodic review | 2, 5, 11, 13, 16 |
| Secure architecture and engineering | Security requirements, architecture decisions, segmentation, secure defaults, threat modelling and change control | 2, 4, 5, 9, 11, 16, 17, 19 |
| Detection, investigation and response | Telemetry, triage, incident classification, containment, evidence preservation, escalation and lessons learned | 3, 6, 8, 10, 11, 16, 17, 18 |
| Vulnerability and exposure management | Discovery, validation, prioritisation, ownership, remediation, exception handling and retesting | 4, 6, 8, 11, 16, 17 |
| Third-party and supply-chain assurance | Due diligence, dependency/supplier visibility, contractual controls, evidence requests, monitoring and exit planning | 1, 2, 6, 13, 14, 17, 19, 20 |
| Privacy and information governance | Data inventory, classification, lawful processing, minimisation, impact assessment, transfer controls and retention | 1, 2, 3, 6, 13, 18, 19, 20 |
| Regulatory mapping and auditability | Applicability assessment, obligations-to-controls traceability, evidence quality, findings and corrective actions | 1, 2, 3, 7, 13, 14, 18, 19, 20 |
| Operational resilience and crisis leadership | Critical service priorities, dependencies, roles, communications, recovery objectives, exercises and improvement | 3, 8, 11, 14, 16, 18, 19, 20 |
| Enterprise and international governance | Decision rights, accountability, stakeholder alignment, market/context analysis, operating model and performance oversight | 9, 10, 12, 14, 18, 19, 20 |
| Security measurement and continual improvement | Baselines, KPIs/KRIs, control effectiveness, trends, exceptions, lessons and improvement backlogs | 1, 3, 7, 8, 14, 16, 18, 19, 20 |

### 2. Frameworks as complementary lenses

The portfolio uses frameworks according to the problem being addressed. They should be combined selectively, not presented as interchangeable checklists.

- **Risk and security management:** ISO/IEC 27001, ISO/IEC 27005, EBIOS Risk Manager, NIST Cybersecurity Framework 2.0 and FAIR-informed analysis.
- **Regulatory and privacy obligations:** NIS2, DORA and GDPR, subject to entity, activity, jurisdiction and applicability analysis.
- **Control and service governance:** COBIT 2019, ISO/IEC 20000 concepts and IT service-management practices.
- **Architecture and engineering:** TOGAF, STRIDE threat modelling, secure SDLC, DevSecOps and infrastructure as code.
- **Identity and cloud:** NIST SP 800-207 Zero Trust concepts, cloud shared-responsibility principles and provider-specific security baselines.
- **Industrial and critical environments:** IEC 62443 concepts, Purdue Model segmentation and safety-aware OT risk management.
- **Software supply chain:** SBOM, SLSA, provenance, dependency analysis and vulnerability management.
- **Continuity and crisis:** business impact analysis, incident command, recovery planning, crisis communications and exercise-based assurance.
- **International operations:** PESTEL, Five Forces, SWOT/TOWS and governance analysis for cross-border operating contexts.

A reference is included only where it supports the lab's stated scope. No lab should imply certification, regulatory approval or complete compliance solely because a framework is named.

### 3. Transfer method: from one environment to another

For each new organisation, technology or sector:

1. **Establish context:** business services, stakeholders, legal entities, jurisdictions, critical assets, dependencies and risk appetite.
2. **Determine applicability:** identify binding legal duties, contractual commitments, sector rules and voluntary frameworks; record exclusions and rationale.
3. **Translate outcomes:** express the desired security or governance outcome as measurable control objectives.
4. **Adapt implementation:** select proportionate technical, procedural and organisational controls for the actual environment.
5. **Assign accountability:** name the control owner, operator, approver, evidence owner and escalation route.
6. **Define assurance:** specify test method, frequency, evidence, pass/fail criteria, exception handling and retest.
7. **Measure and improve:** monitor effectiveness, residual risk, operational impact and corrective-action completion.

The reusable asset is the method and control objective. The implementation must be adapted; copying a configuration or checklist without context is not transferability.

### 4. Examples of cross-lab transfer

- **From cloud to industrial operations:** reuse asset inventory, identity governance, segmentation, logging, vulnerability prioritisation and exception management, while adapting change windows and safety constraints to OT.
- **From regulatory risk to engineering:** translate risk-register entries and obligations into architecture requirements, CI/CD gates, cloud guardrails and testable evidence.
- **From incident response to enterprise resilience:** connect detection and forensics (Lab 3) with crisis roles, executive decisions, communications and recovery exercises (Lab 18).
- **From privacy to supplier assurance:** reuse data classification, processing records, transfer assessments and evidence requests when evaluating cloud providers and subcontractors.
- **From software supply chain to vulnerability management:** connect SBOM and provenance (Lab 17) to exposure triage, remediation ownership, exception approval and retesting (Lab 8).
- **From enterprise architecture to international expansion:** reuse capability mapping, decision rights, risk ownership and performance measures when entering a new jurisdiction or integrating an acquired entity.
- **From M&A diligence to integration governance:** use Lab 19 to connect target screening, evidence quality, valuation assumptions, mandatory deal gates, Day 1 readiness and synergy ownership.
- **From geopolitical exposure to capital allocation:** use Lab 20 to connect country-risk evidence, scenarios, early-warning indicators, supplier dependencies and staged investment decisions.

### 5. Sector and organisational applicability

The methods can be adapted, subject to a fresh context and applicability assessment, to:
- Financial services, insurance and payment services.
- Manufacturing, agribusiness, logistics and industrial groups.
- Energy, utilities, transport and other critical infrastructure.
- Healthcare, life sciences and other sensitive-data environments.
- Telecommunications, technology providers, SaaS and cloud services.
- Public administration, international organisations and regulated service providers.
- Multinational groups, subsidiaries, joint ventures and cross-border acquisitions.

This is a transferability map, not a claim that one implementation is suitable for every sector. Safety, privacy, sovereignty, availability, scale, legacy technology, supplier concentration and local law can materially change the design.

### 6. Evidence standard for portfolio claims

For each lab, distinguish clearly between:
- **Documented design:** architecture, control rationale, procedures and assumptions are described.
- **Static or automated validation:** code, configuration, policy or workflow checks have passed.
- **Local runtime validation:** the service or integration has been started and tested in a controlled environment.
- **External integration validation:** a real provider or third-party integration has been tested with authorised access.
- **Operational exercise:** people, roles, communications and recovery procedures have been exercised and evidenced.
- **Production assurance:** deployment and control effectiveness have been assessed in an authorised production environment.

Do not describe a higher level of validation than the evidence supports. Record date, environment, commit, test result, limitations and outstanding actions.

### 7. Portfolio-level outcome
Together, the laboratories demonstrate a lifecycle: understand context and risk; design governance and architecture; implement preventive and detective controls; validate and operate them; preserve evidence; respond and recover; and improve through measurement and oversight. The same lifecycle can be applied beyond the specific tools, scenarios and frameworks used in these repositories.

---

## Français

### Objet
Les 20 laboratoires constituent un portefeuille cohérent, et non 20 démonstrations isolées d'outils. Ils illustrent l'adaptation de capacités réutilisables de sécurité et de gouvernance à différentes technologies, organisations, activités et réglementations.

Un référentiel n'est ni un outil, ni une certification, ni un substitut au jugement professionnel. Les correspondances présentées sont des références pédagogiques et de conception limitées au périmètre de chaque laboratoire. L'applicabilité, le choix des contrôles et l'interprétation juridique doivent être validés pour chaque organisation.

### 1. Modèle de compétences transversales

| Compétence transférable | Éléments réutilisables dans différents environnements | Laboratoires représentatifs |
|---|---|---|
| Identification, analyse et traitement des risques | Contexte, actifs, menaces, vulnérabilités, impacts, vraisemblance, traitement, risque résiduel et acceptation | 1, 2, 8, 11, 12, 13, 16, 18, 19, 20 |
| Conception et assurance des contrôles | Traduction des obligations et risques en objectifs de contrôle, preuves de mise en œuvre, tests et remédiation | 1, 2, 4, 7, 9, 13, 14, 17, 19, 20 |
| Gouvernance des identités et des accès | Cycle de vie des identités, moindre privilège, séparation des tâches, accès privilégiés, identités de service et revues périodiques | 2, 5, 11, 13, 16 |
| Architecture et ingénierie sécurisées | Exigences de sécurité, décisions d'architecture, segmentation, paramètres sécurisés, modélisation des menaces et gestion des changements | 2, 4, 5, 9, 11, 16, 17, 19 |
| Détection, investigation et réponse | Télémétrie, qualification, classification, confinement, préservation des preuves, escalade et retour d'expérience | 3, 6, 8, 10, 11, 16, 17, 18 |
| Gestion des vulnérabilités et de l'exposition | Découverte, validation, priorisation, responsabilité, remédiation, dérogations et contre-tests | 4, 6, 8, 11, 16, 17 |
| Assurance des tiers et de la chaîne d'approvisionnement | Due diligence, visibilité des dépendances/fournisseurs, contrôles contractuels, demandes de preuves, surveillance et sortie | 1, 2, 6, 13, 14, 17, 19, 20 |
| Protection de la vie privée et gouvernance de l'information | Inventaire, classification, licéité, minimisation, analyse d'impact, transferts et conservation | 1, 2, 3, 6, 13, 18, 19, 20 |
| Cartographie réglementaire et auditabilité | Analyse d'applicabilité, traçabilité obligations-contrôles, qualité des preuves, constats et actions correctives | 1, 2, 3, 7, 13, 14, 18, 19, 20 |
| Résilience opérationnelle et pilotage de crise | Priorités des services critiques, dépendances, rôles, communications, objectifs de reprise, exercices et amélioration | 3, 8, 11, 14, 16, 18, 19, 20 |
| Gouvernance d'entreprise et internationale | Droits de décision, responsabilités, alignement des parties prenantes, analyse du contexte et des marchés, modèle opérationnel et pilotage | 9, 10, 12, 14, 18, 19, 20 |
| Mesure de la sécurité et amélioration continue | Référentiels de base, KPI/KRI, efficacité des contrôles, tendances, dérogations, retours d'expérience et plans d'amélioration | 1, 3, 7, 8, 14, 16, 18, 19, 20 |

### 2. Référentiels comme angles complémentaires

Le portefeuille mobilise les référentiels selon le problème traité. Ils doivent être combinés de manière sélective et ne sont pas des listes de contrôle interchangeables.

- **Gestion des risques et sécurité :** ISO/IEC 27001, ISO/IEC 27005, EBIOS Risk Manager, NIST Cybersecurity Framework 2.0 et analyse inspirée de FAIR.
- **Obligations réglementaires et vie privée :** NIS2, DORA et RGPD, sous réserve de l'analyse de l'entité, de l'activité, de la juridiction et de l'applicabilité.
- **Gouvernance des contrôles et services :** COBIT 2019, concepts ISO/IEC 20000 et pratiques de gestion des services IT.
- **Architecture et ingénierie :** TOGAF, modélisation STRIDE, SDLC sécurisé, DevSecOps et infrastructure as code.
- **Identités et cloud :** principes Zero Trust de NIST SP 800-207, responsabilité partagée du cloud et référentiels de sécurité propres aux fournisseurs.
- **Environnements industriels et critiques :** concepts IEC 62443, segmentation selon le modèle Purdue et gestion des risques OT tenant compte de la sûreté.
- **Chaîne d'approvisionnement logicielle :** SBOM, SLSA, provenance, analyse des dépendances et gestion des vulnérabilités.
- **Continuité et crise :** analyse d'impact métier, commandement d'incident, planification de reprise, communication de crise et assurance par exercices.
- **Opérations internationales :** PESTEL, cinq forces, SWOT/TOWS et analyse de gouvernance des opérations transfrontalières.

La mention d'un référentiel ne doit jamais laisser entendre une certification, une approbation réglementaire ou une conformité complète.

### 3. Méthode de transfert d'un environnement à un autre

Pour chaque nouvelle organisation, technologie ou secteur :

1. **Établir le contexte :** services métier, parties prenantes, entités juridiques, juridictions, actifs critiques, dépendances et appétence au risque.
2. **Déterminer l'applicabilité :** obligations légales, engagements contractuels, règles sectorielles et référentiels volontaires ; documenter les exclusions et leur justification.
3. **Traduire les résultats attendus :** exprimer les objectifs de sécurité et de gouvernance sous forme d'objectifs de contrôle mesurables.
4. **Adapter la mise en œuvre :** sélectionner des contrôles techniques, organisationnels et procéduraux proportionnés à l'environnement réel.
5. **Attribuer les responsabilités :** nommer le propriétaire du contrôle, l'opérateur, l'approbateur, le responsable des preuves et le circuit d'escalade.
6. **Définir l'assurance :** méthode et fréquence des tests, preuves, critères de réussite/échec, gestion des dérogations et contre-tests.
7. **Mesurer et améliorer :** suivre l'efficacité, le risque résiduel, l'impact opérationnel et l'exécution des actions correctives.

L'actif réutilisable est la méthode et l'objectif de contrôle. La mise en œuvre doit être adaptée ; copier une configuration ou une checklist sans tenir compte du contexte ne constitue pas un transfert de compétences.

### 4. Exemples de transfert entre laboratoires

- **Du cloud vers l'industrie :** réutiliser l'inventaire des actifs, la gouvernance des identités, la segmentation, la journalisation, la priorisation des vulnérabilités et la gestion des dérogations, en adaptant les fenêtres de changement et les contraintes de sûreté OT.
- **Du risque réglementaire vers l'ingénierie :** traduire les risques et obligations en exigences d'architecture, contrôles CI/CD, garde-fous cloud et preuves testables.
- **De la réponse aux incidents vers la résilience d'entreprise :** relier la détection et la forensique (Lab 3) aux rôles de crise, décisions exécutives, communications et exercices de reprise (Lab 18).
- **De la vie privée à l'assurance fournisseur :** réutiliser classification, registres de traitement, évaluations de transfert et demandes de preuves lors de l'évaluation de fournisseurs cloud et sous-traitants.
- **De la chaîne logicielle à la gestion des vulnérabilités :** relier SBOM et provenance (Lab 17) à la qualification de l'exposition, aux responsables de remédiation, aux dérogations approuvées et aux contre-tests (Lab 8).
- **De l'architecture d'entreprise à l'expansion internationale :** réutiliser cartographie des capacités, droits de décision, responsabilités sur les risques et indicateurs de performance lors d'une entrée sur un nouveau marché ou de l'intégration d'une acquisition.

### 5. Applicabilité sectorielle et organisationnelle

Sous réserve d'une nouvelle analyse du contexte et de l'applicabilité, ces méthodes peuvent être adaptées aux secteurs suivants :
- Services financiers, assurance et services de paiement.
- Industrie manufacturière, agro-industrie, logistique et groupes industriels.
- Énergie, services publics, transport et autres infrastructures critiques.
- Santé, sciences de la vie et environnements traitant des données sensibles.
- Télécommunications, fournisseurs technologiques, SaaS et services cloud.
- Administrations publiques, organisations internationales et prestataires réglementés.
- Groupes multinationaux, filiales, coentreprises et acquisitions transfrontalières.

Il s'agit d'une cartographie de transférabilité, et non de l'affirmation qu'une même mise en œuvre convient à tous les secteurs. Sûreté, vie privée, souveraineté, disponibilité, échelle, technologies historiques, concentration des fournisseurs et droit local peuvent modifier sensiblement la conception.

### 6. Niveau de preuve des affirmations du portefeuille

Pour chaque laboratoire, distinguez clairement :
- **Conception documentée :** architecture, justification des contrôles, procédures et hypothèses décrites.
- **Validation statique ou automatisée :** contrôles du code, de la configuration, des politiques ou des workflows réussis.
- **Validation en exécution locale :** service ou intégration démarré et testé dans un environnement contrôlé.
- **Validation d'intégration externe :** fournisseur réel ou intégration tierce testés avec un accès autorisé.
- **Exercice opérationnel :** rôles, communications et procédures de reprise exercés et documentés.
- **Assurance en production :** déploiement et efficacité des contrôles évalués dans un environnement de production autorisé.

Ne revendiquez jamais un niveau de validation supérieur aux preuves disponibles. Consignez la date, l'environnement, le commit, le résultat, les limites et les actions restantes.

### 7. Résultat à l'échelle du portefeuille
Ensemble, les laboratoires couvrent un cycle complet : comprendre le contexte et les risques ; concevoir la gouvernance et l'architecture ; mettre en œuvre des contrôles préventifs et détectifs ; les valider et les exploiter ; préserver les preuves ; répondre et rétablir les services ; puis améliorer les dispositifs grâce à la mesure et au pilotage. Ce cycle est applicable au-delà des outils, scénarios et référentiels utilisés dans ces dépôts.
