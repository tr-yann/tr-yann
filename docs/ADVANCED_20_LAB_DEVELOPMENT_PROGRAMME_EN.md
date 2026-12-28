# Advanced Dual-Track Portfolio Development Programme
## Version 1.0 | 28 December 2026

**Purpose:** Convert the 20-lab target architecture into an advanced-level development and validation programme. This document is a technical and analytical specification, not a claim that the work packages are already implemented.

## Non-negotiable quality policy

No lab is to be simplified into an introductory tutorial, stripped of existing capabilities, or reclassified as beginner-level. Existing working functionality, tests, documentation and specialist subject matter must be preserved unless a documented defect justifies a change.

Every enhancement must increase at least one of: technical depth, analytical rigour, assurance quality, decision usefulness, reproducibility, research readiness or commercial applicability. Avoid cosmetic churn.

For every lab:
- Preserve existing advanced capabilities and regression-test them.
- Use authoritative standards and primary sources, with versions and access dates.
- State assumptions, threat/risk model, constraints and non-goals.
- Provide advanced implementation or analytical artefacts, not only descriptive prose.
- Include positive, negative, boundary and failure-mode validation.
- Document evidence, residual risk, trade-offs and limitations.
- Produce executive-level and specialist-level outputs.
- Maintain substantive EN/FR parity.
- Map both doors and all five pathways, using Primary, Supporting, Exploratory or N/A with rationale.
- Never claim production use, client delivery, certification, academic credit or empirical research without evidence.
- Keep all work free of automated decision systems/ML/opaque automated decision systems/model-based decision systems. Lab 15 is deterministic and rule-based only.

## Advanced completion standard

A lab is complete only when its work products are fit for a senior technical interview or senior advisory discussion, not merely when a README is polished.

### Technical labs
1. Architecture and data-flow diagrams with trust boundaries.
2. Threat model and abuse cases.
3. Secure configuration and least-privilege model.
4. Reproducible environment and pinned dependencies.
5. Automated tests covering failure paths and security properties.
6. CI quality and security checks with least-privilege permissions.
7. Evidence pack: logs, test outputs, sample reports and limitations.
8. Operational runbook, rollback/recovery and change controls.
9. Executive risk and investment summary.

### Strategy, governance and research labs
1. Explicit problem statement, decision context and scope.
2. Framework and source register with authoritative citations.
3. Transparent analytical method and assumptions.
4. Stakeholder, jurisdiction and governance analysis.
5. Scenario, sensitivity and uncertainty treatment.
6. Evidence register and reproducibility notes.
7. Executive decision brief and specialist annex.
8. Consulting delivery method with boundaries and acceptance criteria.
9. Doctoral research note with defensible question, theory, method, data and ethics where relevant.

## Lab-by-lab advanced work packages

### Lab 01 - NIS2/DORA Risk Management (Door A; Door B supporting)
- Expand control mapping into a versioned requirements-to-control-to-evidence traceability model. Record applicability, entity type, jurisdiction, accountable owner, evidence quality, control design and operating effectiveness separately.
- Add risk scenarios, inherent/residual risk rationale, control dependencies, third-party concentration and ICT service criticality. Separate NIS2 and DORA applicability; do not imply that one mapping establishes legal compliance.
- Build a risk register with treatment decisions, accountable owners, due dates, residual-risk acceptance and escalation triggers.
- Provide executive risk dashboard, board/CODIR decision memo and regulatory change impact process.
- Tests: missing evidence, stale evidence, contradictory mappings, non-applicable controls, incomplete ownership, residual risk beyond tolerance.
- Pathway outputs: EMP executive risk case; CONSULT assessment method and evidence pack; PHD study design on regulatory implementation; INST cross-border applicability analysis; ENTERPRISE resilience investment prioritisation.

### Lab 02 - Multiframwork Cloud Landing Zone (Door A)
- Define a multi-account AWS reference architecture with identity federation, organisation guardrails, network segmentation, central logging, key management, backup, security services and policy-as-code.
- Implement Terraform modules with version constraints, remote state protections, deterministic plans, input validation and policy checks. Separate deployable code from illustrative examples.
- Add threat model, architecture decision records, control-to-resource traceability, operational ownership and cost/security trade-off analysis.
- Validate with static checks and isolated live test account where authorised; record cloud spend and teardown procedure.
- Tests: public exposure, privilege escalation paths, logging gaps, key-policy errors, region restrictions, drift and failed deployment rollback.
- Pathway outputs: cloud/security architecture employment case; scoped cloud landing-zone advisory; research note on cloud governance; enterprise cloud operating-cost and risk case.

### Lab 03 - Detection, Response and Reporting (Door A)
- Define detection engineering lifecycle: telemetry source, data quality, analytic hypothesis, rule logic, ATT&CK mapping, severity, false-positive rationale and owner.
- Add a curated detection catalogue with test fixtures, alert triage, investigation timeline, evidence preservation and escalation criteria.
- Build incident playbooks for selected high-impact scenarios, including containment decision gates, communications, recovery and lessons learned.
- Establish SOC measures with definitions and caveats: MTTD/MTTR only when timestamps and scope support calculation; coverage and false-positive measures must have denominators.
- Test detection logic with benign/malicious synthetic events, missing fields, clock skew and duplicate events.
- Outputs: senior SOC leadership case; detection maturity service; research question on detection governance; institutional incident coordination model.

### Lab 04 - Secure DevSecOps Pipeline (Door A)
- Extend threat modelling and secure SDLC controls across source, build, dependency, container, artifact and deployment stages.
- Define SAST/SCA/secrets/container/IaC scanning policy, severity thresholds, exception expiry and accountable risk acceptance.
- Add artifact integrity, provenance, immutable release evidence, branch protection assumptions and pipeline permission analysis.
- Validate that deliberately vulnerable fixtures cannot enter the secure release path; test fail-open/fail-closed behaviour and scanner outages.
- Outputs: product-security engineering case; secure pipeline assessment; research note on software assurance governance; procurement requirements for secure delivery.

### Lab 05 - Zero Trust IAM (Door A)
- Model identity lifecycle, joiner/mover/leaver, RBAC/ABAC boundaries where applicable, service identities, federation, privileged access and emergency access.
- Add access certification, toxic-combination checks, entitlement drift and least-privilege review.
- Test pagination, nested groups, disabled users, stale tokens, partial API failure, rate limiting, service accounts and permission boundaries against a live isolated IdP when authorised.
- Produce IAM control matrix, access-review report, privileged-access operating model and executive exception dashboard.
- Outputs: IAM architecture employment case; authorised IAM assessment method; identity-governance research note; cross-entity federation and partnership access model.

### Lab 06 - Threat Intelligence Pipeline (Door A; Door B supporting)
- Define intelligence requirements and collection/processing/dissemination lifecycle; use STIX/TAXII where appropriate and document interoperability assumptions.
- Preserve source provenance, confidence, handling restrictions, timestamps, expiry, false-positive corrections and indicator lifecycle.
- Add enrichment policy, deduplication, scoring rationale and analyst review; do not turn confidence scores into unsupported certainty.
- Test malformed feeds, revoked indicators, stale indicators, TLS failures, authentication failure, rate limits and partial ingestion.
- Outputs: CTI capability case; intelligence programme assessment; research note on intelligence-to-risk decisions; institutional information-sharing governance.

### Lab 07 - ISO 27001 Lead Auditor (Door A; Door B supporting)
- Build a complete audit lifecycle: programme, scope, criteria, risk-based plan, sampling rationale, evidence requests, interviews, control tests, findings and follow-up.
- Separate policy existence, design adequacy, implementation and operating effectiveness. Trace each finding to objective evidence and criteria.
- Add audit workpapers, evidence register, finding taxonomy, root-cause analysis, corrective-action verification and management review pack.
- Include auditor independence, competence, confidentiality and sampling limitations.
- Outputs: ISMS leadership case; readiness/internal audit service framework; research on assurance effectiveness; institutional accountability model.

### Lab 08 - Vulnerability Management (Door A)
- Integrate asset criticality, exposure, exploitability, threat intelligence, compensating controls and business impact into prioritisation.
- Define remediation SLAs by risk tier, exception approval, expiry, risk acceptance, retest and escalation.
- Add asset coverage, ageing, recurrence, remediation effectiveness and overdue-risk dashboards with explicit denominator definitions.
- Test duplicate findings, missing asset ownership, disputed severity, false positives, reopened findings and exception expiry.
- Outputs: vulnerability programme leadership case; authorised exposure/remediation review method; research note on remediation governance; supplier-risk coordination.

### Lab 09 - TOGAF Enterprise Architecture (Doors A and B)
- Extend architecture repository with business capability map, value streams, stakeholder concerns, baseline/target states, gaps and transition architectures.
- Connect business strategy, operating model, application/data/technology architecture, cybersecurity and organisational capabilities.
- Add architecture decision records, principles, dependencies, investment sequencing, benefits hypotheses and architecture governance.
- Include at least one integrated case connecting international growth, acquisition/integration or industrial transformation to IT/security architecture.
- Outputs: enterprise architecture/transformation leadership case; operating-model advisory; research on organisational transformation; enterprise investment roadmap.

### Lab 10 - Cyber Diplomacy and Attribution (Doors A and B)
- Build an evidence-provenance model distinguishing technical indicators, contextual evidence, analytic inference and public attribution statements.
- Define confidence levels and competing hypotheses; record alternative explanations and information gaps.
- Analyse international law, diplomatic norms, state practice and institutional mechanisms using dated primary sources.
- Add executive decision briefs for policy, business exposure and cross-border incident response without asserting attribution beyond evidence.
- Outputs: cyber policy/risk employment case; strategic cyber-risk advisory; doctoral research on cyber diplomacy; institutional coordination and geopolitical exposure brief.

### Lab 11 - OT/ICS Security Architecture (Door A; Door B supporting)
- Expand asset inventory, zones/conduits, Purdue model and IEC 62443 security-level rationale with safety and availability constraints.
- Model industrial processes, trust boundaries, remote access, engineering workstations, historians, safety systems and supplier access.
- Add threat scenarios, consequence analysis, segmentation design, monitoring strategy, backup/recovery and safe change procedures.
- Test in isolated simulation only. No scanning, active testing or configuration change on operational OT without explicit written authorisation and safety governance.
- Outputs: industrial CISO/OT leadership case; authorised OT assessment; doctoral cyber-physical resilience proposal; critical-infrastructure continuity and investment case.

### Lab 12 - International Governance and Expansion (Door B; Door A supporting)
- Develop a market-entry decision model with market attractiveness, institutional quality, regulatory exposure, competitive structure, operating constraints and strategic fit.
- Compare entry modes: export, distributor, licensing, JV, acquisition and greenfield, with governance/control implications.
- Add stakeholder and partner due diligence, country-risk scenarios, local operating model, compliance obligations and exit/contingency triggers.
- Build a financial business case with explicit assumptions, scenario and sensitivity analysis, cash-flow timing, FX and working-capital considerations.
- Outputs: international management case; market-entry advisory package; doctoral internationalisation research; institutional programme governance and enterprise expansion plan.

### Lab 13 - Data Privacy Governance (Doors A and B)
- Build processing inventory, controller/processor roles, purpose/legal basis, data flows, retention, rights handling, DPIA and transfer-risk register.
- Map jurisdictional requirements with authoritative sources and effective dates. Separate legal interpretation from operational control evidence.
- Add privacy control testing, vendor/processor assurance, incident/breach workflow and records of accountability.
- Test incomplete inventories, incompatible purposes, expired retention, cross-border transfers and processor evidence gaps.
- Outputs: privacy governance case; scoped privacy-control assessment; doctoral cross-border accountability study; data-sharing governance for partnerships and acquisitions.

### Lab 14 - IT Governance and Programme Management (Doors A and B)
- Integrate strategic alignment, portfolio governance, investment appraisal, benefits realisation, programme controls, risk, procurement and service performance.
- Define KPI/KRI catalogue with owners, formulas, sources, frequency, thresholds, caveats and escalation.
- Add budget planning, forecast/actual variance, scenario analysis, resource capacity and portfolio prioritisation.
- Build steering committee pack with decision requests, options, trade-offs, dependencies and accountability.
- Outputs: DSI/IT governance leadership case; programme assurance service; doctoral strategic-alignment study; corporate investment and performance model.

### Lab 15 - Deterministic Governance (Doors A and B)
- Preserve explicit deterministic rules and decision tables. Model rule ownership, precedence, effective dates, versioning, traceability, audit logs and human review.
- Add rule conflict detection, boundary tests, change approval, rollback, explainability and evidence retention.
- Assess legal and organisational accountability only within a clearly scoped jurisdiction and decision context.
- Tests: overlapping rules, missing inputs, boundary values, rule changes, inconsistent outcomes and unauthorised modification.
- Outputs: governance/internal-control case; deterministic process assurance service; doctoral accountability study; auditable enterprise policy implementation.
- **Scope restriction:** no automated decision systems, opaque automated decision systems, LLMs, statistical learning or model-based decision systems.

### Lab 16 - Cloud Security Posture (Door A)
- Extend posture checks to organisation/multi-account inventory, control coverage, configuration drift, exception lifecycle and ownership.
- Enforce account/region boundaries, least privilege, dry-run, approval, idempotency, rollback and partial-failure handling.
- Add evidence snapshots, change records, remediation outcomes and executive posture trend reporting.
- Test missing account identity, cross-account findings, stale resources, API throttling, partial failures and rollback.
- Outputs: cloud security leadership case; authorised CSPM review; research on continuous control assurance; cloud investment and risk oversight.

### Lab 17 - Software Supply Chain Security (Door A; Door B supporting)
- Extend SBOM lifecycle across generation, validation, storage, change comparison, dependency ownership and release linkage.
- Add provenance/attestation and signing verification where feasible; distinguish an SBOM from proof of build integrity.
- Define vulnerability policy, exploitability context, exception expiry, supplier evidence and release-blocking criteria.
- Test malformed SBOM, missing package metadata, stale component data, signature failure, scanner outage and threshold edge cases.
- Outputs: product/supply-chain security case; supplier assurance assessment; research on dependency governance; M&A technology and third-party risk input.

### Lab 18 - Crisis Management (Doors A and B)
- Build integrated cyber, operational, geopolitical and business-continuity scenarios with injects, roles, decision rights and escalation triggers.
- Define crisis governance, legal/compliance coordination, communications, stakeholder management, recovery objectives and resource prioritisation.
- Add exercise controller guide, observer evidence, decision log, after-action report and tracked improvement plan.
- Distinguish tabletop design, exercise delivery and independently evaluated performance.
- Outputs: resilience leadership case; tabletop and readiness service; doctoral crisis-governance study; institutional coordination and enterprise continuity model.

### Lab 19 - M&A and Corporate Development (Door B; Door A as technology/cyber due diligence)
**Proposed new repository.**
- Deal thesis: strategic fit, adjacency, capability acquisition, market consolidation, geographic expansion and portfolio rationale.
- Target screening: sector, geography, ownership, market position, customer concentration, management, strategic assets and disqualifiers.
- Due diligence workstreams: commercial, financial, accounting, tax, legal, regulatory, HR, operations, technology, cybersecurity, privacy, IP, ESG and geopolitical exposure.
- Financial analysis: historical quality of earnings concepts, working capital, net debt, cash-flow forecast, DCF, trading/transaction comparables, valuation ranges and sensitivity. Use clearly labelled fictional data unless licensed/public sources support real cases.
- Deal mechanics: enterprise-to-equity bridge, consideration, earn-outs, warranties/indemnities, conditions precedent and financing considerations at an educational analytical level.
- Integration: Day 1 readiness, operating model, governance, synergy register, TSA dependencies, culture/people, IT/security integration, 100-day plan and benefits tracking.
- Produce investment committee memo, due diligence tracker, red-flag report, valuation model, integration roadmap and post-deal KPI dashboard.
- Research: M&A integration, governance, internationalisation, risk allocation or synergy realisation with defensible methodology.

### Lab 20 - Geopolitical and Country Risk Intelligence (Door B; Door A supporting)
**Proposed new repository.**
- Country risk framework spanning political stability, institutions, rule of law, sovereign/macro-financial conditions, currency/transfer risk, sanctions, trade restrictions, conflict, social conditions, climate/resource exposure and strategic infrastructure.
- Source hierarchy: official government and multilateral sources, legislation/sanctions lists, central banks, statistics agencies, treaty/institutional material, then reputable research and media with provenance.
- Distinguish facts, estimates, forecasts, scenarios and analyst judgements. Track source date, confidence, bias, uncertainty and contradictions.
- Build country profiles, exposure maps, risk register, scenario narratives, early-warning indicators and decision triggers.
- Include sanctions screening process design and legal review boundaries; do not present a desk tool as legal clearance.
- Connect geopolitical scenarios to supply chains, market entry, M&A, capital allocation, insurance, people safety and business continuity.
- Produce board-level country-risk brief, investment exposure memo, scenario matrix, early-warning dashboard and mitigation options.
- Research: geopolitical risk and international investment, strategic autonomy, supply-chain resilience or institutional governance.

## Cross-lab integration

- Labs 01, 07, 13 and 14 share governance, evidence and risk-control traceability patterns.
- Labs 02, 04, 05, 16 and 17 share secure engineering, identity, configuration and supply-chain assurance patterns.
- Labs 03, 06, 08 and 18 share incident, intelligence, vulnerability and resilience workflows.
- Labs 09, 12, 14 and 19 share strategy, operating model, investment and transformation methods.
- Labs 10, 12, 18, 19 and 20 share geopolitical, institutional and cross-border scenario analysis.
- Labs 01, 11, 16, 17, 18 and 20 support integrated industrial, supplier and geopolitical resilience.

Shared templates may be reused, but each lab must retain its own technical or analytical substance. Do not copy generic filler across repositories.

## Delivery sequence

### Gate 0 - Baseline preservation
Record current main commit, tests, workflows, dependencies, existing artefacts, known defects and maturity. No destructive refactor without a documented reason.

### Gate 1 - Advanced foundations
Complete deep work in Labs 12, 14 and 09 for Door B and Labs 07, 01 and 11 for Door A. Establish the strategic and technical quality bar.

### Gate 2 - Advanced implementation
Complete Labs 03, 16, 02, 04, 05, 06, 08 and 17 with reproducible tests and validation evidence.

### Gate 3 - Cross-door integration
Complete Labs 10, 13, 15 and 18. Build cross-border, institutional, organisational and research deliverables.

### Gate 4 - New strategic domains
Create Labs 19 and 20 as separate repositories once repository creation is available. Until then, maintain their full specifications here and do not claim repository existence.

### Gate 5 - Pathway packaging
Create separate Door A and Door B employment case studies, EI consulting service assets, doctoral research packages and institutional/international case studies.

## Programme status register

Use a status per work package: Not started, In progress, Implemented, Tested, Validated in context, Independently reviewed, Operationally adopted. Each status must link to a commit and evidence. Do not infer completion from a documentation-only PR.

