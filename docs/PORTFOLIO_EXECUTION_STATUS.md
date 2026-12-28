# Dual-Track Portfolio Execution Status
## Verified status | 28 December 2026

This register separates completed GitHub changes from planned work and external validation that has not been performed. It is not a claim that every target enhancement is complete.

## Portfolio-wide architecture

| Deliverable | Status | Evidence |
|---|---|---|
| Door A / Door B dual-identity architecture | Merged | [Master specification](PORTFOLIO_MASTER_SPEC_EN.md) |
| Five pathways across the portfolio | Merged | [Detailed bilingual matrix for 18 existing and 2 proposed labs](PORTFOLIO_PATHWAY_MATRIX_EN_FR.md) |
| INSEEC MSc IBM subject mapping | Merged | Master specification, curriculum-to-lab mapping |
| Advanced-level non-dilution standard | Merged | [Advanced 20-lab programme](ADVANCED_20_LAB_DEVELOPMENT_PROGRAMME_EN.md) |
| Lab 19 M&A specification | Merged | [M&A specification](proposed-labs/LAB19_MA_CORPORATE_DEVELOPMENT_SPEC_EN.md) |
| Lab 20 geopolitical/country-risk specification | Merged | [Geopolitical specification](proposed-labs/LAB20_GEOPOLITICAL_COUNTRY_RISK_SPEC_EN.md) |

## Existing 18 repositories

The bilingual pathway mapping file is present on the main branch of all 18 existing repositories. All 18 local notes have now been replaced with subject-specific Door A/Door B positioning, five pathway statuses, concrete evidence products and assurance limitations. The central matrix provides the portfolio-wide crosswalk. Pathway mapping does not imply that every planned technical or commercial deliverable is complete.

| Lab | Repository | Mapping on main | Advanced implementation status in this phase |
|---|---|---:|---|
| 01 | NIS2/DORA Risk Management | Verified | Risk-register governance assurance added: score reconciliation, residual risk, treatment governance, appetite escalation and validation of all 30 register entries. PR #9 merged after CI and secret scan passed. Local five-pathway mapping tailored and merged. |
| 02 | Cloud Landing Zone | Verified | Existing Terraform and control-mapping baseline preserved; live AWS validation not performed. Local five-pathway mapping tailored and merged. |
| 03 | Detection and Response | Verified | Existing Wazuh/SOC baseline preserved; further detection-engineering enhancement not yet implemented. Local five-pathway mapping tailored and merged. |
| 04 | DevSecOps | Verified | Existing secure pipeline and isolated vulnerable fixture preserved. Local five-pathway mapping tailored and merged. |
| 05 | Zero Trust IAM | Verified | Existing scanner baseline preserved; live identity-provider validation not performed. Local five-pathway mapping tailored and merged. |
| 06 | Threat Intelligence | Verified | Existing ingestion/validation baseline preserved. Local five-pathway mapping tailored and merged. |
| 07 | ISO 27001 Audit | Verified | Evidence provenance and SHA-256 integrity manifest added with metadata validation, tamper detection tests and bilingual handling guidance. PR #11 merged after CI and secret scan passed. Local five-pathway mapping tailored and merged. |
| 08 | Vulnerability Management | Verified | Existing remediation and risk-prioritisation baseline preserved. Local five-pathway mapping tailored and merged. |
| 09 | TOGAF Enterprise Architecture | Verified | Deterministic capability-investment portfolio optimiser added with budget constraints, mandatory initiatives, dependency closure, cycle detection, tie-breaking and automated tests. Local five-pathway mapping tailored and merged. |
| 10 | Cyber Diplomacy | Verified | Existing evidence and attribution scope preserved. Local five-pathway mapping tailored and merged. |
| 11 | OT/ICS Security | Verified | Deterministic zone/conduit design assurance added: Purdue-level adjacency, SL-T/SL-A gap, monitoring, encryption compensation, safety review and bidirectional Level 0/1 checks. PR #8 merged after CI and secret scan passed; no operational OT testing. Local five-pathway mapping tailored and merged. |
| 12 | International Governance and Expansion | Verified | Advanced deterministic market-entry and country-risk engines merged; sourced country case and cross-border M&A scenario work remains. Local five-pathway mapping tailored and merged. |
| 13 | Data Privacy Governance | Verified | Existing privacy and transfer-governance baseline preserved. Local five-pathway mapping tailored and merged. |
| 14 | IT Governance and Programme Management | Verified | Advanced M&A due diligence and integration governance work product and deterministic DCF valuation model merged. Local five-pathway mapping tailored and merged. |
| 15 | Deterministic Governance | Verified | Deterministic rule-based scope preserved; no model-based decision systems. Local five-pathway mapping tailored and merged; CI explicitly guards the repository's deterministic scope. |
| 16 | Cloud Security Posture | Verified | Existing guarded remediation and account-boundary controls preserved. Local five-pathway mapping tailored and merged. |
| 17 | Software Supply Chain Security | Verified | Existing SBOM and vulnerability gate baseline preserved. Local five-pathway mapping tailored and merged. |
| 18 | Crisis Management | Verified | Existing crisis governance and exercise-design baseline preserved. Local five-pathway mapping tailored and merged. |

## New advanced implementation delivered

### Lab 01 — Risk-register governance assurance
- Reconciles inherent risk scores and constrains residual exposure.
- Validates risk ownership, treatment, framework-control mappings and accepted-risk governance.
- Escalates residual exposure against an explicit risk-appetite threshold.
- Tests the actual 30-risk repository register, not only synthetic unit-test records.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab1-nis2-dora-risk-management/pull/9

### Lab 07 — Evidence provenance and integrity
- Metadata-only evidence manifest with source, control, collector, timestamp, classification, retention and SHA-256 digest.
- Integrity verification detects content changes without storing the evidence payload.
- Bilingual handling, privacy and assurance limitations documented.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab7-iso27001-lead-auditor/pull/11

### Lab 11 — OT zone and conduit design assurance
- Deterministic zone/conduit model with Purdue level, SL-T/SL-A, direction, protocol/ports, owner, approval, risk reference, monitoring and encryption.
- Flags unsafe design patterns and missing assurance evidence, including Level 0/1 bidirectional paths.
- Bilingual methodology and automated tests; CI also builds and health-checks the isolated PLC simulator.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab11-ot-ics-security-architecture/pull/8
- No live plant, PLC or operational network validation was performed.

### Lab 09 — Capability-investment portfolio optimiser
- Deterministic initiative scoring across strategic alignment, expected benefit, urgency and risk reduction.
- Budget-constrained exhaustive selection with mandatory initiatives, dependency closure and cycle detection.
- Deterministic tie-breaking and bounded search size.
- Automated tests for budget feasibility, dependencies, mandatory commitments, invalid inputs and reproducibility.
- Bilingual methodology, governance roles and five pathway applications.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab9-togaf-enterprise-architecture/pull/8
- Scores are ordinal management judgements, not forecasts or guaranteed financial returns.

### Lab 12 — Market-entry decision model
- Deterministic weighted scoring with source references and evidence-quality labels.
- Evidence-quality sensitivity bounds, clearly distinguished from statistical confidence intervals.
- Mandatory gates override the weighted score.
- Scenario analysis with validated probabilities and bounded criterion adjustments.
- Input validation and automated tests.
- Methodology and limitations documented in English and French.
- Merged into main. The code is illustrative decision support, not a real market assessment or automated investment decision.

### Lab 14 — M&A governance
- Integrated stage gates and workstreams for commercial, financial, legal, tax, operational, HR, technology, cyber, privacy, ESG and geopolitical diligence.
- Evidence quality, red-flag classification and transaction decision impact.
- Pre-close, Day 1, 30-day and 100-day integration control model.
- Synergy and value-realisation governance, executive dashboard and five pathway applications.
- Full English/French deliverables and repository-contract test.
- Merged into main. Illustrative framework only, not evidence of a real transaction.

### Lab 14 — DCF valuation model
- Deterministic DCF, terminal value, enterprise-to-equity bridge and sensitivity grid.
- Input validation and automated tests, including edge cases.
- Bilingual methodology and assumptions.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab14-it-governance-program-management/pull/10

## Cross-pathway packages published

- [Employment Positioning and Case Studies](EMPLOYMENT_POSITIONING_CASE_STUDIES_EN_FR.md): separate Door A and Door B propositions, interview cases, CV hierarchy and evidence discipline. Door A uses verified industrial CISO experience; Door B is explicitly portfolio-led.
- [EI Consulting Service Architecture](EI_CONSULTING_SERVICE_ARCHITECTURE_EN_FR.md): Door A, Door B and cross-door service designs with scope, deliverables, exclusions, client inputs, acceptance criteria, delivery lifecycle, commercial/legal controls and pricing variables.
- [Doctoral Research Pathways](DOCTORAL_RESEARCH_PATHWAYS_EN_FR.md): separate Door A industrial cyber-resilience and Door B international growth/M&A/geopolitical governance prospectuses, with questions, theoretical lenses, methods, data access, ethics, literature protocol and readiness gates.

These are portfolio planning and positioning assets. They do not constitute signed consulting engagements, submitted doctoral applications, approved ethics protocols, completed literature reviews or empirical research.

## Proposed standalone repositories

Repository creation is not exposed by the currently available GitHub integration. The specifications are in main, and tracked issues are open:
- [Issue #5: create Lab 19 M&A and Corporate Development](https://github.com/tr-yann/tr-yann/issues/5)
- [Issue #6: create Lab 20 Geopolitical and Country Risk Intelligence](https://github.com/tr-yann/tr-yann/issues/6)

Do not describe Labs 19 and 20 as existing repositories until they are created and their initial content is published.

## Remaining programme work

The following work is still outstanding and must not be inferred as completed:
1. Complete the deeper technical and subject-specific baseline audit for all 18 repositories, including workflow/release history, sources, tests, limitations and evidence maturity.
2. Implement and validate the remaining advanced work packages in Labs 02-06, 08, 10, 13, 15-18, beyond existing baselines and pathway mapping.
3. Apply the Lab 12 models to a fully sourced, dated country case and integrate cross-border M&A decision scenarios, clearly separating desk research from field validation.
4. Create standalone repositories 19 and 20 when repository creation is available; current integration supports repository contents and PRs but not repository creation.
5. Tailor the published Door A and Door B employment cases to actual target vacancies and create evidence sheets for each application.
6. Validate the EI service architecture against registration, insurance, contracts, tax, liability and delivery capability before commercial launch.
7. Progress both doctoral prospectuses through supervisor/programme fit, structured literature review, research design, data access, ethics and funding feasibility.
8. Build sourced institutional/international case studies and enterprise/investment outputs.
9. Validate any claims involving live cloud, identity, OT/ICS, tabletop exercises, client delivery or independent review in the appropriate authorised environment.

## Maturity labels

Use only the highest evidence-backed label:
- Documented
- Implemented
- Tested
- Validated in context
- Independently reviewed
- Operationally adopted

A documentation merge does not imply implementation. Passing CI proves only the checks actually run. Simulations and fictional case studies are not client results.
