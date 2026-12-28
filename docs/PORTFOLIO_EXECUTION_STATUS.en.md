# Dual-Track Portfolio Execution Status
## Verified status | 28 December 2026 - refreshed after additional implementation PRs

This register separates completed GitHub changes from planned work and external validation that has not been performed. It is not a claim that every target enhancement is complete.

## Portfolio-wide architecture

| Deliverable | Status | Evidence |
|---|---|---|
| Door A / Door B dual-identity architecture | Merged | [Master specification](PORTFOLIO_MASTER_SPEC.en.md) |
| Five pathways across the portfolio | Merged | [Detailed bilingual matrix for all 20 active laboratories](PORTFOLIO_PATHWAY_MATRIX.en-fr.md) |
| INSEEC MSc IBM subject mapping | Merged | Master specification, curriculum-to-lab mapping |
| Advanced-level non-dilution standard | Merged | [Advanced 20-lab programme](ADVANCED_20_LAB_DEVELOPMENT_PROGRAMME.en.md) |
| Lab 19 M&A specification | Merged | [M&A specification](LAB19_MA_CORPORATE_DEVELOPMENT_SPEC.en-fr.md) |
| Lab 20 geopolitical/country-risk specification | Merged | [Geopolitical specification](LAB20_GEOPOLITICAL_COUNTRY_RISK_SPEC.en-fr.md) |

## Original 18 repository baseline verification - 28 December 2026

This historical read-only snapshot covered the original 18 laboratories, before the standalone publication of Labs 19 and 20. All 18 default-branch README files were retrievable at that point. The latest commit in each repository has a completed, successful push-triggered `Repository quality` workflow run; all 18 source-validation jobs and all 18 secret-scan jobs also completed successfully. Lab 04 additionally passed its dedicated `Secure DevSecOps Pipeline` and `Security Scans` job. This is repository continuity and CI evidence, not a full source-code audit, independent review, live deployment or operational-effectiveness assessment. The detailed scope, repository list and limitations are recorded in [the baseline verification report](REPOSITORY_BASELINE_VERIFICATION_2026-12-28.en.md).

## Lab 19 and Lab 20 standalone implementation - current status

Both laboratories are active standalone repositories. The central repository retains only their permanent specifications and portfolio records. Temporary prototype copies have been removed.

- **Lab 19 - M&A and Corporate Development:** target screening, evidence-aware DCF valuation, enterprise-to-equity bridge, WACC and terminal-growth sensitivity, due diligence evidence register, evidence freshness, mandatory deal gates, integration workstream governance, Day 1 readiness, synergy tracking and synthetic transaction case.
- **Lab 20 - Geopolitical and Country Risk:** inherent and residual risk assessment, evidence coverage, scenario validation, early-warning thresholds, stale-data escalation, source references, indicator ownership, exposure links and synthetic country case.
- Both repositories include English and French READMEs, bilingual advanced specifications, methodology, data dictionaries, governance guidance, worked case studies, synthetic datasets, executable examples, automated tests and GitHub Actions quality workflows.
- Both models are deterministic and transparent. Lab 15 remains strictly deterministic and rule-based. No probabilistic scoring or opaque decision mechanisms are used.
- Synthetic data and examples are not real transaction, investment, legal, sanctions or country-intelligence decisions.

Links: [Lab 19 repository](https://github.com/tr-yann/lab19-ma-corporate-development) | [Lab 20 repository](https://github.com/tr-yann/lab20-geopolitical-country-risk) | [Lab 19 bilingual specification](LAB19_MA_CORPORATE_DEVELOPMENT_SPEC.en-fr.md) | [Lab 20 bilingual specification](LAB20_GEOPOLITICAL_COUNTRY_RISK_SPEC.en-fr.md).

## Portfolio content-policy remediation - 28 December 2026

The public documentation policy check initially reported 189 findings across 607 informational files. The affected documents were normalized without removing technical lab scope: typographic dash characters were replaced with standard hyphens, and unrelated topic references were rewritten as concise scope statements. The successful workflow run for commit `1a5e9c6eeb2b2e99325627288ae946451e98f44d` scanned 607 informational files across the profile and the original 18 laboratories and reported: `PASSED: no prohibited terminology, typographic dashes or pictographic symbols found.` The final 20-laboratory content-policy workflow now scans the profile and all 20 active laboratory repositories.

## Original 18 laboratories: implementation record

The bilingual pathway mapping file is present on the main branch of all 18 existing repositories. All 18 local notes have now been replaced with subject-specific Door A/Door B positioning, five pathway statuses, concrete evidence products and assurance limitations. The central matrix provides the portfolio-wide crosswalk. Pathway mapping does not imply that every planned technical or commercial deliverable is complete.

| Lab | Repository | Mapping on main | Advanced implementation status in this phase |
|---|---|---:|---|
| 01 | NIS2/DORA Risk Management | Verified | Risk-register governance assurance added: score reconciliation, residual risk, treatment governance, appetite escalation and validation of all 30 register entries. PR #9 merged after CI and secret scan passed. Local five-pathway mapping tailored and merged. |
| 02 | Cloud Landing Zone | Verified | KMS-backed S3 and CloudTrail log encryption, automatic key rotation, scoped CloudTrail key access and TLS-only bucket transport merged in PR #10 after Terraform tests and secret scan passed. Live AWS validation not performed. |
| 03 | Detection and Response | Verified | Static Wazuh custom-rule assurance, severity/group/MITRE/correlation validation and fail-closed illustrative response gates (IP validation, allowlist, reputation lookup, human approval, temporary block and rollback) merged in PR #9. CI and secret scan passed; no production firewall integration. |
| 04 | DevSecOps | Verified | Secure-companion regression tests for SQL injection bypass, password-hash storage, token non-issuance and health-endpoint disclosure merged in PR #8 after CI, Semgrep/Trivy security scans and secret scan passed. Intentionally vulnerable SAST fixture remains isolated. |
| 05 | Zero Trust IAM | Verified | Keycloak scanner now requires HTTPS for non-loopback hosts and fails closed on repeated/duplicate pagination pages, malformed resources and excessive pagination. PR #10 merged after CI and secret scan passed. Direct group-membership scope retained; no live Keycloak validation. |
| 06 | Threat Intelligence | Verified | Detection export now requires confidence >=70, source provenance and explicit analyst review; fictional training actor/domain corrected. PR #10 merged after CI, secret scan and runtime MISP stack smoke test passed. No real-world attribution or production ingestion is claimed. |
| 07 | ISO 27001 Audit | Verified | Evidence provenance and SHA-256 integrity manifest added with metadata validation, tamper detection tests and bilingual handling guidance. PR #11 merged after CI and secret scan passed. Local five-pathway mapping tailored and merged. |
| 08 | Vulnerability Management | Verified | Deterministic evidence-aware prioritisation engine added with separate inherent/residual scores, mandatory P1 escalation gates, separate evidence coverage and automated tests. PR #9 merged after CI and secret scan passed. |
| 09 | TOGAF Enterprise Architecture | Verified | Deterministic capability-investment portfolio optimiser added with budget constraints, mandatory initiatives, dependency closure, cycle detection, tie-breaking and automated tests. Local five-pathway mapping tailored and merged. |
| 10 | Cyber Diplomacy | Verified | Deterministic evidence-completeness validator merged in PR #9; distinguishes technical activity, infrastructure, actor clustering, state sponsorship and public attribution, enforces provenance/cut-off/independent-source gates and never produces an automated attribution. CI and secret scan passed. |
| 11 | OT/ICS Security | Verified | Deterministic zone/conduit design assurance added: Purdue-level adjacency, SL-T/SL-A gap, monitoring, encryption compensation, safety review and bidirectional Level 0/1 checks. PR #8 merged after CI and secret scan passed; no operational OT testing. Local five-pathway mapping tailored and merged. |
| 12 | International Governance and Expansion | Verified | Advanced deterministic market-entry and country-risk engines plus a dated, fully sourced France-Côte d'Ivoire desk-research case and cross-border M&A decision scenarios merged in PR #12. Customer discovery, partner due diligence and field validation remain open. |
| 13 | Data Privacy Governance | Verified | Deterministic cross-border transfer assurance engine merged in PR #9 after CI and secret scan passed; mechanism-specific evidence gates, processor/onward-transfer controls, risk escalation and human-review-only outcome. No legal approval is automated. |
| 14 | IT Governance and Programme Management | Verified | Advanced M&A due diligence and integration governance work product and deterministic DCF valuation model merged. Local five-pathway mapping tailored and merged. |
| 15 | Deterministic Governance | Verified | Versioned deterministic rules engine merged in PR #10: exact predicates, mandatory-rule precedence, conflict-to-review, no-match-to-review, time-bound authorised overrides and SHA-256 decision trace. CI and secret scan passed. No statistical/model-based decision systems. |
| 16 | Cloud Security Posture | Verified | Existing guarded remediation and account-boundary controls preserved. Local five-pathway mapping tailored and merged. |
| 17 | Software Supply Chain Security | Verified | CycloneDX structural validator and image-bound SBOM SHA-256 manifest merged in PR #10 after CI, Grype and secret scan passed. CI retained the unsigned manifest as an artifact; it is not a signed attestation. |
| 18 | Crisis Management | Verified | Deterministic tabletop decision-log and recovery-gate validator merged in PR #10 after CI and secret scan passed. Designed exercise remains explicitly not conducted; no real exercise or recovery is claimed. |

## New advanced implementation delivered

### Lab 01 - Risk-register governance assurance
- Reconciles inherent risk scores and constrains residual exposure.
- Validates risk ownership, treatment, framework-control mappings and accepted-risk governance.
- Escalates residual exposure against an explicit risk-appetite threshold.
- Tests the actual 30-risk repository register, not only synthetic unit-test records.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab1-nis2-dora-risk-management/pull/9

### Lab 07 - Evidence provenance and integrity
- Metadata-only evidence manifest with source, control, collector, timestamp, classification, retention and SHA-256 digest.
- Integrity verification detects content changes without storing the evidence payload.
- Bilingual handling, privacy and assurance limitations documented.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab7-iso27001-lead-auditor/pull/11

### Lab 11 - OT zone and conduit design assurance
- Deterministic zone/conduit model with Purdue level, SL-T/SL-A, direction, protocol/ports, owner, approval, risk reference, monitoring and encryption.
- Flags unsafe design patterns and missing assurance evidence, including Level 0/1 bidirectional paths.
- Bilingual methodology and automated tests; CI also builds and health-checks the isolated PLC simulator.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab11-ot-ics-security-architecture/pull/8
- No live plant, PLC or operational network validation was performed.

### Lab 09 - Capability-investment portfolio optimiser
- Deterministic initiative scoring across strategic alignment, expected benefit, urgency and risk reduction.
- Budget-constrained exhaustive selection with mandatory initiatives, dependency closure and cycle detection.
- Deterministic tie-breaking and bounded search size.
- Automated tests for budget feasibility, dependencies, mandatory commitments, invalid inputs and reproducibility.
- Bilingual methodology, governance roles and five pathway applications.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab9-togaf-enterprise-architecture/pull/8
- Scores are ordinal management judgements, not forecasts or guaranteed financial returns.

### Lab 12 - Market-entry decision model
- Deterministic weighted scoring with source references and evidence-quality labels.
- Evidence-quality sensitivity bounds, clearly distinguished from statistical confidence intervals.
- Mandatory gates override the weighted score.
- Scenario analysis with validated probabilities and bounded criterion adjustments.
- Input validation and automated tests.
- Methodology and limitations documented in English and French.
- Merged into main. The code is illustrative decision support, not a real market assessment or automated investment decision.

### Lab 14 - M&A governance
- Integrated stage gates and workstreams for commercial, financial, legal, tax, operational, HR, technology, cyber, privacy, ESG and geopolitical diligence.
- Evidence quality, red-flag classification and transaction decision impact.
- Pre-close, Day 1, 30-day and 100-day integration control model.
- Synergy and value-realisation governance, executive dashboard and five pathway applications.
- Full English/French deliverables and repository-contract test.
- Merged into main. Illustrative framework only, not evidence of a real transaction.

### Lab 14 - DCF valuation model
- Deterministic DCF, terminal value, enterprise-to-equity bridge and sensitivity grid.
- Input validation and automated tests, including edge cases.
- Bilingual methodology and assumptions.
- Merged into main after source-validation and secret-scan passed: https://github.com/tr-yann/lab14-it-governance-program-management/pull/10


### Lab 02 - KMS-backed audit-log archive
- Dedicated customer-managed KMS key with automatic rotation and a 30-day deletion recovery window.
- CloudTrail log-file encryption and S3 default encryption use the dedicated key.
- CloudTrail key access scoped to the expected source account and trail ARN.
- S3 bucket policy denies non-TLS transport; existing versioning, Block Public Access and CloudTrail integrity validation remain.
- Terraform mock-provider tests cover key rotation, key window, key alias, KMS encryption and transport policy.
- PR #10 merged after Terraform source validation/tests and secret scan passed: https://github.com/tr-yann/lab2-multiframework-cloud-landing-zone/pull/10
- No live AWS deployment, CloudTrail delivery test or operational recovery validation is claimed.

### Lab 03 - Detection engineering and response assurance
- Static validation of custom Wazuh rules, including XML validity, unique rule IDs, severity, description, groups, MITRE references, correlation thresholds and field declarations.
- Fail-closed response sequence with IP validation, allowlist checks, reputation lookup, mandatory human approval, time-bounded containment and scheduled rollback.
- Regression tests assert ordering, approval evidence, failure behaviour and rollback timing.
- PR #9 merged after source-validation and secret-scan passed: https://github.com/tr-yann/lab3-detection-response-reporting/pull/9
- No production firewall, reputation, ticketing or approval connector is implemented; the playbook action names are illustrative contracts.

### Lab 05 - IAM scanner transport and pagination integrity
- HTTPS required for non-loopback Keycloak endpoints; embedded credentials, query strings and fragments rejected.
- Pagination fails closed on malformed items, repeated pages, duplicate resource IDs and excessive page counts.
- Regression tests and bilingual assurance guidance.
- PR #10 merged after source-validation and secret-scan passed: https://github.com/tr-yann/lab5-zero-trust-iam/pull/10
- Scope remains direct membership in the two configured groups; effective permissions, nested role composition and live service-account permissions are not fully assessed.

### Lab 04 - Secure application regression assurance
- Added SQL-injection authentication-bypass regression, one-way password-hash persistence verification, no improvised token issuance and minimal health-endpoint disclosure tests.
- Preserved the deliberately vulnerable fixture as an isolated SAST training target and retained the secure companion's production limitations.
- PR #8 merged after source validation, secret scan and the existing Semgrep/Trivy security-scan workflow passed: https://github.com/tr-yann/lab4-secure-devsecops-pipeline/pull/8

### Lab 06 - CTI provenance and detection-enablement gate
- IOCs remain non-detection by default.
- MISP detection export requires confidence >=70, a source reference and explicit analyst review.
- Confidence, source provenance and review status are preserved in the exported attribute comment.
- Training actor and domain are explicitly fictional.
- PR #10 merged after source validation, runtime MISP stack smoke test and secret scan passed: https://github.com/tr-yann/lab6-threat-intelligence-pipeline/pull/10
- Confidence is an analyst judgement, not a calibrated probability or proof of maliciousness; no real-world attribution or production ingestion is claimed.

### Lab 08 - Evidence-aware vulnerability prioritisation
- Deterministic weighted model covering CVSS, asset criticality, exposure, exploit evidence, threat relevance and business impact.
- Separate inherent and residual scores; mandatory P1 gates for confirmed exploitation, safety impact and critical internet-exposed assets.
- Evidence-field coverage reported separately and never used to discount risk.
- Bilingual methodology and regression tests.
- PR #9 merged after source-validation and secret-scan passed: https://github.com/tr-yann/lab8-vulnerability-management/pull/9
- Ordinal inputs are management judgements, not calibrated probabilities or automated risk acceptance.

### Lab 13 - Cross-border transfer assurance
- Deterministic evidence gates for adequacy, SCCs, BCRs and derogations.
- Common evidence requirements for onward transfers, processor chain, government access, access controls, encryption and key control.
- Distinguishes blocked, held, escalated and ready-for-human-review outcomes; never approves a transfer automatically.
- Ordinal risk and evidence completeness remain separate.
- Bilingual methodology and regression tests.
- PR #9 merged after source validation and secret scan passed: https://github.com/tr-yann/lab13-data-privacy-governance/pull/9
- No legal opinion, TIA/DPIA or lawful-transfer determination is claimed.

### Lab 15 - Deterministic decision trace and override assurance
- Versioned rules with exact scalar predicates, unique IDs, explicit rationales and deterministic precedence.
- Mandatory rules cannot be overridden; conflicting mandatory rules and conflicting same-priority rules default to REVIEW.
- No-match defaults to REVIEW; non-mandatory overrides require actor, independent approver, reason, timestamp and expiry.
- Policy and decision SHA-256 digests with full rule-by-rule trace.
- PR #10 merged after CI and secret scan passed: https://github.com/tr-yann/lab15-algorithmic-governance/pull/10
- Digests are not signatures or trusted timestamps; production needs authenticated identity and immutable external logging. The system remains strictly deterministic and rule-based.

### Lab 18 - Crisis decision-log and recovery-gate assurance
- Added a deterministic validator for unique decision IDs, timezone-aware timestamps, evidence, uncertainty, impact, authority, action owner, deadline, dependency, review trigger and approval status.
- Conducted-exercise records require participant/facilitator metadata, after-action review and six recovery acceptance gates with owners and evidence references.
- Design-only packs are explicitly distinguished from conducted exercises; untested or failed gates prevent executive-readiness status.
- PR #10 merged after CI and secret scan passed: https://github.com/tr-yann/lab18-crisis-management/pull/10
- The validator does not declare a real service recovered or accept residual risk.

### Lab 17 - CycloneDX SBOM integrity and image binding
- Validates CycloneDX version, component identities, Package URL syntax, supported hash algorithms/digest lengths, duplicate bom-ref values and dependency references.
- Binds the SBOM SHA-256 digest to the local Docker image ID and image reference in a separate manifest.
- CI validates the generated SBOM before Grype scanning and retains the manifest as a 30-day artifact.
- Generator uses temporary files so an invalid SBOM does not replace the previous output.
- PR #10 merged after source validation, Grype scan and secret scan passed: https://github.com/tr-yann/lab17-software-supply-chain-security/pull/10
- Manifest is explicitly unsigned; it is not a digital signature, trusted timestamp or SLSA build attestation.

### Lab 10 - Cyber attribution evidence assurance
- Added a deterministic evidence-completeness validator distinguishing technical activity, infrastructure relationships, actor clustering, state sponsorship and public attribution.
- Requires provenance, collection cut-off, integrity, chain of custody, source independence, direction, alternative hypotheses and explicit limitations.
- State-level claims require at least three independent source groups, intelligence corroboration, legal review and dissenting assessment; public attribution additionally requires an authorised policy-decision reference.
- PR #9 merged after source validation and secret scan passed: https://github.com/tr-yann/lab10-cyber-diplomacy-attribution/pull/9
- No confidence score, actor identification, state-responsibility determination or public attribution is automated.

### Lab 12 - France-Côte d'Ivoire market-entry case
- Added a bilingual, dated desk-research case using IMF, World Bank, French Treasury, Ivorian Customs, CEPICI and Presidency sources.
- Explicitly reconciles different macroeconomic forecast vintages rather than presenting a false consensus.
- Analyses the December 2026 reform of the investment-promotion institution and flags transition-related process uncertainty.
- Applies the market-entry and country-risk engines with source references, evidence-quality labels, scenario assumptions and mandatory gates.
- Integrates hypothetical distributor, subsidiary, JV and acquisition options with cross-border M&A due-diligence workstreams linked to Lab 14.
- PR #12 merged after source validation, automated tests, Bandit and secret scan passed: https://github.com/tr-yann/lab12-international-governance-expansion/pull/12
- Model result is NO-GO for irreversible capital commitment because five mandatory gates remain unproven. This is a hypothetical desk case, not a client mandate or real investment recommendation.
- Field validation, customer discovery, partner due diligence and local legal/tax review remain outstanding.

## Cross-pathway packages published

- [Employment Positioning and Case Studies](EMPLOYMENT_POSITIONING_CASE_STUDIES.en-fr.md): separate Door A and Door B propositions, interview cases, CV hierarchy and evidence discipline. Door A uses verified industrial CISO experience; Door B is explicitly portfolio-led.
- [EI Consulting Service Architecture](EI_CONSULTING_SERVICE_ARCHITECTURE.en-fr.md): Door A, Door B and cross-door service designs with scope, deliverables, exclusions, client inputs, acceptance criteria, delivery lifecycle, commercial/legal controls and pricing variables.
- [Doctoral Research Pathways](DOCTORAL_RESEARCH_PATHWAYS.en-fr.md): separate Door A industrial cyber-resilience and Door B international growth/M&A/geopolitical governance prospectuses, with questions, theoretical lenses, methods, data access, ethics, literature protocol and readiness gates.

These are portfolio planning and positioning assets. They do not constitute signed consulting engagements, submitted doctoral applications, approved ethics protocols, completed literature reviews or empirical research.

## Remaining programme work

The following work remains open and must not be inferred as completed:

1. Complete deeper technical and subject-specific assurance across all 20 laboratories, including source review, test coverage, workflow history, evidence maturity, limitations and independent challenge.
2. Continue the advanced work packages across the 20 laboratories without reducing existing scope or implementation depth. The programme remains the controlling checklist.
3. Complete Lab 12 field validation through customer interviews, partner due diligence, local legal and tax review, and refreshed evidence from the relevant investment-promotion institutions.
4. Tailor the published Door A and Door B employment cases to actual target vacancies and create evidence sheets for each application.
5. Validate the EI service architecture against registration, insurance, contracts, tax, liability and delivery capability before commercial launch.
6. Progress both doctoral prospectuses through supervisor and programme fit, structured literature review, research design, data access, ethics and funding feasibility.
7. Build sourced institutional and international case studies and enterprise or investment outputs.
8. Validate claims involving live cloud, identity, OT/ICS, tabletop exercises, client delivery or independent review in the appropriate authorised environment.

## Maturity labels

Use only the highest evidence-backed label:
- Documented
- Implemented
- Tested
- Validated in context
- Independently reviewed
- Operationally adopted

A documentation merge does not imply implementation. Passing CI proves only the checks actually run. Simulations and fictional case studies are not client results.


## Lab 19 and Lab 20 standalone implementation - 28 December 2026

Both repositories are active and populated on their `main` branches.

### Lab 19 - M&A, Corporate Development and Investment Governance
- Repository: https://github.com/tr-yann/lab19-ma-corporate-development
- Implemented deterministic target screening, evidence-aware DCF valuation, enterprise-to-equity bridge and WACC / terminal-growth sensitivity.
- Added a due diligence evidence register, evidence freshness checks, mandatory deal gates, integration workstream governance, Day 1 readiness checks and synergy tracking.
- Added English and French READMEs, advanced bilingual specification, methodology, data dictionary and governance guidance.
- Added synthetic case data, an integrated runnable case script, a bilingual worked case study and a GitHub Actions quality workflow.
- Latest GitHub Actions run completed successfully: 18/18 unit tests, Python compilation, integrated synthetic transaction case and strengthened content policy check passed.
- CI success confirms the configured software checks only. It does not validate valuation assumptions, evidence quality, transaction suitability or a real integration.

### Lab 20 - Geopolitical Risk, Country Intelligence and International Investment Strategy
- Repository: https://github.com/tr-yann/lab20-geopolitical-country-risk
- Implemented evidence-aware inherent and residual risk assessment, evidence coverage, scenario validation and deterministic early-warning indicator thresholds.
- Added stale-data escalation, source references, indicator ownership, exposure links and review limitations.
- Added English and French READMEs, advanced bilingual specification, methodology, data dictionary and governance guidance.
- Added synthetic country case data, an integrated runnable case script, a bilingual worked case study and a GitHub Actions quality workflow.
- Latest GitHub Actions run completed successfully: 15/15 unit tests, Python compilation, integrated synthetic country-risk case and strengthened content policy check passed.
- No live country intelligence, sanctions screening, field validation, legal clearance or investment decision is claimed.

Both repositories are public and use MIT licensing. Their models use explicit deterministic rules and transparent calculations. All sample data is synthetic.


The final quality workflows additionally scan all tracked Markdown, Python, YAML and JSON files for non-standard dash characters, non-ASCII pictographic or other symbol characters, and Unicode format controls. Both latest runs passed this check. Standard ASCII punctuation and the syntax required by code and Markdown remain permitted.


### Final standalone repository verification - latest commits
- Lab 19: https://github.com/tr-yann/lab19-ma-corporate-development/actions/runs/52375520750
- Lab 20: https://github.com/tr-yann/lab20-geopolitical-country-risk/actions/runs/52375533963
- Both latest workflows completed successfully after the bilingual README and worked-case updates.
- Lab 19: 18/18 unit tests passed; Python compilation passed; integrated synthetic transaction case ran successfully; content policy passed across 15 text files.
- Lab 20: 15/15 unit tests passed; Python compilation passed; integrated synthetic country-risk case ran successfully; content policy passed across 14 text files.
- The content policy checks non-standard Unicode dash characters, non-ASCII symbols and pictographs, and Unicode format controls. It permits ordinary ASCII syntax and French accents.


## Complete portfolio inventory and cleanup verification

- The linked GitHub account exposes 22 repositories in this portfolio set: 20 numbered laboratories, the central portfolio repository and the separate EI SaaS platform repository.
- All 20 laboratory repositories have an English and French README. The first 18 use a combined bilingual README; Labs 19 and 20 use separate English and French README files. The substantive specifications, methodology, governance and worked cases are bilingual where applicable.
- Latest push-triggered Repository quality runs on the main branch completed successfully for all 20 laboratories. Lab 04 also passed its dedicated Secure DevSecOps Pipeline workflow.
- The standalone Lab 19 and Lab 20 quality workflows each passed their tests, Python compilation, integrated synthetic case execution and content policy checks.
- The latest central content policy run, [52383824234](https://github.com/tr-yann/tr-yann/actions/runs/52383824234), scanned 642 informational files across the profile and all 20 laboratories. It passed checks for prohibited terminology, typographic dashes, pictographic symbols, decorative separators, non-ASCII symbols and format controls.
- The obsolete staging prototypes, staging-only workflow and repository-creation bootstrap script have been removed from the central repository. Permanent bilingual specifications remain in the central `docs/` directory.
- No local Windows temporary folders were deleted because the local workstation filesystem is not accessible through the connected GitHub integration. The repository-side cleanup is complete.


The final documentation policy now checks all 20 laboratories and the central portfolio for restricted terminology, typographic dash characters, pictographic symbols, decorative separators, non-ASCII symbols and embedded format controls. A leading UTF-8 byte-order mark is treated as an encoding signature rather than visible content. Mathematical, financial and process notation in the affected bilingual documents has been converted to plain text without changing the underlying meaning.


## Bilingual file naming and repository hygiene

The 20 laboratories now use a consistent language suffix convention: `.en.md` for English-only files, `.fr.md` for French-only files and `.en-fr.md` for genuinely combined bilingual files. The root `README.md` in each laboratory is a short bilingual index. Labs 01 to 18 retain their full combined overview in `README.en-fr.md`; Labs 19 and 20 retain separate `README.en.md` and `README.fr.md` files.

All internal document references, test path expectations and the repository quality workflow validators were updated. The temporary migration utility and workflow were removed from all 20 laboratories after the migration. The 22 accessible portfolio repositories were also checked for temporary, staging, backup, scratch and cache artifacts; none were found. The canonical convention is documented in [the bilingual naming standard](PORTFOLIO_LANGUAGE_NAMING_STANDARD.en-fr.md).

The rename was structural only. Existing technical content, implementation, tests, evidence and scope were preserved. The naming migration does not itself constitute an independent technical audit or live operational validation.


The final language contract is now enforced in every laboratory repository. Each laboratory has an automated test for its bilingual README index and canonical language suffixes. Labs 19 and 20 additionally test that every combined `.en-fr.md` specification includes both English and French content markers. The repository quality workflows continue to validate local Markdown links and English/French document pairs where that validator is configured.


## Main README and final documentation alignment

The root `README.md` now includes a complete numbered index of all 20 active laboratories in English and French, followed by the detailed domain-based descriptions. Lab 15 is explicitly described as deterministic and rule-based, with versioned rules, decision traceability and controlled overrides.

The English-only implementation documents identified during the final naming audit were moved to explicit `.en.md` paths and given matching `.fr.md` counterparts in Labs 01, 02, 03, 04 and 06. The original unsuffixed files were removed only after both language-specific files were published. The remaining repository-level `CHANGELOG.md`, `CONTRIBUTING.md` and `SECURITY.md` files are standard repository metadata entry points; shared technical folders remain language-neutral rather than being given misleading language suffixes.

The EI SaaS repository `tr-yann/davy-yann-gbahou-ei-saas-platform` was rechecked and remains private.


## Final verification and repository state - 28 December 2026

All 20 laboratories have a completed successful latest main-branch Repository quality workflow after the final language-document changes. The runs below are the verified latest runs for this completion pass.

| Lab | Repository quality run |
|---|---|
| 01 | [52386618847](https://github.com/tr-yann/lab1-nis2-dora-risk-management/actions/runs/52386618847) |
| 02 | [52386626764](https://github.com/tr-yann/lab2-multiframework-cloud-landing-zone/actions/runs/52386626764) |
| 03 | [52387230107](https://github.com/tr-yann/lab3-detection-response-reporting/actions/runs/52387230107) |
| 04 | [52386646733](https://github.com/tr-yann/lab4-secure-devsecops-pipeline/actions/runs/52386646733) |
| 05 | [52383245883](https://github.com/tr-yann/lab5-zero-trust-iam/actions/runs/52383245883) |
| 06 | [52386653161](https://github.com/tr-yann/lab6-threat-intelligence-pipeline/actions/runs/52386653161) |
| 07 | [52383267941](https://github.com/tr-yann/lab7-iso27001-lead-auditor/actions/runs/52383267941) |
| 08 | [52383274717](https://github.com/tr-yann/lab8-vulnerability-management/actions/runs/52383274717) |
| 09 | [52383281200](https://github.com/tr-yann/lab9-togaf-enterprise-architecture/actions/runs/52383281200) |
| 10 | [52383287123](https://github.com/tr-yann/lab10-cyber-diplomacy-attribution/actions/runs/52383287123) |
| 11 | [52383307000](https://github.com/tr-yann/lab11-ot-ics-security-architecture/actions/runs/52383307000) |
| 12 | [52383314290](https://github.com/tr-yann/lab12-international-governance-expansion/actions/runs/52383314290) |
| 13 | [52383320559](https://github.com/tr-yann/lab13-data-privacy-governance/actions/runs/52383320559) |
| 14 | [52383325755](https://github.com/tr-yann/lab14-it-governance-program-management/actions/runs/52383325755) |
| 15 | [52383333720](https://github.com/tr-yann/lab15-algorithmic-governance/actions/runs/52383333720) |
| 16 | [52383349645](https://github.com/tr-yann/lab16-cloud-security-posture/actions/runs/52383349645) |
| 17 | [52383356463](https://github.com/tr-yann/lab17-software-supply-chain-security/actions/runs/52383356463) |
| 18 | [52383363607](https://github.com/tr-yann/lab18-crisis-management/actions/runs/52383363607) |
| 19 | [52383180544](https://github.com/tr-yann/lab19-ma-corporate-development/actions/runs/52383180544) |
| 20 | [52383187468](https://github.com/tr-yann/lab20-geopolitical-country-risk/actions/runs/52383187468) |

The final central content policy run, [52387703513](https://github.com/tr-yann/tr-yann/actions/runs/52387703513), passed after the README and language-document updates. It scanned 642 informational files across the central profile and all 20 laboratories. No prohibited terminology, typographic dashes, pictographic symbols, decorative separators or non-ASCII symbols were reported.

The final repository-tree audit found no legacy language suffixes and no temporary, staging, backup, scratch or cache artifacts in the 20 laboratories, central portfolio repository or EI SaaS repository. The account inventory contains 22 repositories: 20 public laboratories, the public central portfolio and the private EI SaaS platform. The EI SaaS repository remains private.

The connected GitHub account does not provide access to the user's local Windows filesystem. Local untracked temporary files outside the 22 repositories have therefore not been inspected or deleted. That local workspace check belongs in the download and population phase and must be run on the user's computer.
