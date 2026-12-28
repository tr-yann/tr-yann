# Dual-Track Portfolio Execution Status
## Verified status | 28 December 2026

This register separates completed GitHub changes from planned work and external validation that has not been performed. It is not a claim that every target enhancement is complete.

## Portfolio-wide architecture

| Deliverable | Status | Evidence |
|---|---|---|
| Door A / Door B dual-identity architecture | Merged | [Master specification](PORTFOLIO_MASTER_SPEC_EN.md) |
| Five pathways across the portfolio | Merged | Employment; consulting/entrepreneurship; doctoral research; institutional/international; investment/enterprise development |
| INSEEC MSc IBM subject mapping | Merged | Master specification, curriculum-to-lab mapping |
| Advanced-level non-dilution standard | Merged | [Advanced 20-lab programme](ADVANCED_20_LAB_DEVELOPMENT_PROGRAMME_EN.md) |
| Lab 19 M&A specification | Merged | [M&A specification](proposed-labs/LAB19_MA_CORPORATE_DEVELOPMENT_SPEC_EN.md) |
| Lab 20 geopolitical/country-risk specification | Merged | [Geopolitical specification](proposed-labs/LAB20_GEOPOLITICAL_COUNTRY_RISK_SPEC_EN.md) |

## Existing 18 repositories

The bilingual pathway mapping file is present on the main branch of all 18 existing repositories. Each mapping distinguishes intended pathway applications from completed evidence.

| Lab | Repository | Mapping on main | Advanced implementation status in this phase |
|---|---|---:|---|
| 01 | NIS2/DORA Risk Management | Verified | Existing advanced baseline preserved; further work package not yet implemented |
| 02 | Cloud Landing Zone | Verified | Existing Terraform and control-mapping baseline preserved; live AWS validation not performed |
| 03 | Detection and Response | Verified | Existing Wazuh/SOC baseline preserved; further detection-engineering enhancement not yet implemented |
| 04 | DevSecOps | Verified | Existing secure pipeline and isolated vulnerable fixture preserved |
| 05 | Zero Trust IAM | Verified | Existing scanner baseline preserved; live identity-provider validation not performed |
| 06 | Threat Intelligence | Verified | Existing ingestion/validation baseline preserved |
| 07 | ISO 27001 Audit | Verified | Existing audit assurance and sampling baseline preserved |
| 08 | Vulnerability Management | Verified | Existing remediation and risk-prioritisation baseline preserved |
| 09 | TOGAF Enterprise Architecture | Verified | Existing architecture and investment-governance baseline preserved |
| 10 | Cyber Diplomacy | Verified | Existing evidence and attribution scope preserved |
| 11 | OT/ICS Security | Verified | Existing simulator, Purdue and IEC 62443 material preserved; no operational OT testing |
| 12 | International Governance and Expansion | Verified | Advanced deterministic market-entry and country-risk engines merged; sourced country case and cross-border M&A scenario work remains |
| 13 | Data Privacy Governance | Verified | Existing privacy and transfer-governance baseline preserved |
| 14 | IT Governance and Programme Management | Verified | Advanced M&A due diligence and integration governance work product and deterministic DCF valuation model merged |
| 15 | Deterministic Governance | Verified | Deterministic rule-based scope preserved; no AI/model-based decision systems |
| 16 | Cloud Security Posture | Verified | Existing guarded remediation and account-boundary controls preserved |
| 17 | Software Supply Chain Security | Verified | Existing SBOM and vulnerability gate baseline preserved |
| 18 | Crisis Management | Verified | Existing crisis governance and exercise-design baseline preserved |

## New advanced implementation delivered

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

## Proposed standalone repositories

Repository creation is not exposed by the currently available GitHub integration. The specifications are in main, and tracked issues are open:
- [Issue #5: create Lab 19 M&A and Corporate Development](https://github.com/tr-yann/tr-yann/issues/5)
- [Issue #6: create Lab 20 Geopolitical and Country Risk Intelligence](https://github.com/tr-yann/tr-yann/issues/6)

Do not describe Labs 19 and 20 as existing repositories until they are created and their initial content is published.

## Remaining programme work

The following work is still outstanding and must not be inferred as completed:
1. Perform a fresh baseline and technical gap audit of all 18 repositories.
2. Implement and validate the advanced work packages in Labs 01-11, 13, 15-18, beyond the existing baseline.
3. Apply the Lab 12 models to a fully sourced, dated country case and integrate cross-border M&A decision scenarios, clearly separating desk research from field validation.
4. Create standalone repositories 19 and 20 when repository creation is available.
5. Build separate Door A and Door B employment case studies.
6. Build scoped EI consulting service methods and client-ready deliverables.
7. Build two distinct doctoral research packages with defensible research questions, literature strategies, methods, data access and ethics.
8. Build institutional/international case studies and enterprise/investment outputs.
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
