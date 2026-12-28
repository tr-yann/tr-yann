# Dual-Track Professional Portfolio Master Specification
## Version 1.0 | 28 December 2026

**Owner:** Davy Yann Gbahou  
**Portfolio:** tr-yann  
**Status:** Governing target architecture. This document defines intended scope; it does not claim that planned enhancements or new repositories have been implemented.

---

## 1. Strategic purpose

The portfolio supports two complementary professional identities across five application pathways. It is not limited to a cybersecurity showcase, management coursework collection or software engineering portfolio.

### Door A: IT, Digital Governance and Cybersecurity Leadership

Senior leadership and consulting in information systems governance, cybersecurity, enterprise risk, security architecture, industrial and critical-infrastructure security, IT performance and organisational resilience.

Target roles include RSSI/CISO, DSI/CIO, Cybersecurity Director, IT Governance Director, GRC leadership, security programme leadership and senior advisory roles.

### Door B: International Business and Organisational Governance

International management, corporate and business strategy, international expansion, M&A and corporate development, geopolitics and country risk, global finance, international trade, partnerships, organisational transformation and sustainable performance.

Target roles include international business and operations leadership, strategy and transformation management, corporate development, international programme leadership and senior management consulting.

### Five application pathways

Every laboratory must be assessed against all five pathways. The expected depth differs by lab. Use primary, supporting, exploratory or not applicable, with a reason where a pathway is not applicable.

1. **EMP - Employment:** evidence for employee-based specialist, management, director and executive roles.
2. **CONSULT - Entrepreneurship and consulting:** reusable methods, scoped services, client-ready deliverables, implementation approaches and commercial opportunities for the EI and future enterprise.
3. **PHD - Doctoral research:** researchable questions, theoretical foundations, literature, methodology, data requirements, ethics, limitations and potential contributions.
4. **INST - Institutional and international:** applicability to international organisations, public institutions, development programmes, cross-border initiatives and multi-stakeholder environments.
5. **ENTERPRISE - Investment and enterprise development:** business creation, corporate development, partnerships, investment decisions, M&A, scalability and long-term organisational value.

A repository can serve several pathways through distinct outputs. A generic README paragraph does not satisfy this requirement.

---

## 2. Portfolio design principles

1. **Dual-track legitimacy:** Door A and Door B are both enduring professional identities.
2. **One shared portfolio, differentiated propositions:** maintain common infrastructure while keeping role narratives, case studies, service catalogues and research directions distinct.
3. **Evidence before claims:** distinguish implemented code, automated tests, simulated exercises, analytical case studies, desk research, real client work, live deployment and independently validated outcomes.
4. **No invented experience:** repositories are portfolio evidence, not proof of client delivery, production operation, certification, academic credit or completed research unless separately substantiated.
5. **No automated decision systems scope:** do not add automated decision systems, opaque automated decision systems, opaque automated decision systems, prompt engineering or model-based decision systems. Lab 15 remains explicitly deterministic and rule-based.
6. **Research integrity:** no fabricated sources, data, interviews, fieldwork, results or literature reviews. Label research proposals and desk-based analyses accurately.
7. **Commercial integrity:** consulting assets must include scope, assumptions, exclusions, authorisation requirements, confidentiality, data handling, deliverables and acceptance criteria where relevant.
8. **Bilingual delivery:** English and French documentation should be equivalent in substance. Prefer one bilingual document where practical; otherwise use clearly paired EN/FR files.
9. **Risk-proportionate implementation:** technical labs require reproducibility and testing; strategic labs require evidence provenance, transparent assumptions, analytical rigour and sensitivity analysis.
10. **Modular evolution:** shared frameworks and templates may be reused, but each lab must retain a clear subject-specific purpose.

---

## 3. Five-pathway evidence standard

Each repository must contain a pathway applicability matrix with these statuses:

- **Primary:** substantial, directly demonstrable evidence.
- **Supporting:** credible contribution, but not the main purpose.
- **Exploratory:** defined future application or research opportunity, not yet validated.
- **N/A:** no meaningful application; explain why.

For each applicable pathway, provide:

### EMP - Employment
- Relevant role families and seniority.
- Competency and responsibility mapping.
- One concise interview-ready case study.
- Decisions, trade-offs, results and limitations.
- Clear distinction between portfolio work and prior professional experience.

### CONSULT - Entrepreneurship and consulting
- Potential service or advisory use case.
- Client profile and problem statement.
- Methodology, phases, inputs, outputs and acceptance criteria.
- Scope boundaries, assumptions, exclusions and client responsibilities.
- Reusable templates and indicative delivery model.
- No implied client engagement or endorsement.

### PHD - Doctoral research
- Research problem and possible research questions.
- Relevant concepts and candidate theoretical lenses.
- Literature search strategy and source register.
- Proposed research design, unit of analysis and methods.
- Data access requirements, ethics, privacy and limitations.
- Potential contribution and next research steps.
- Accurate label: proposal, desk research, pilot, empirical study or completed research.
- No claim of peer review, publication or doctoral validation unless it exists.

### INST - Institutional and international
- Institutional or cross-border use case.
- Stakeholder and governance map.
- Jurisdictional, regulatory, cultural and operational considerations.
- Accountability and assurance model.
- Adaptation limits across countries and institutional contexts.

### ENTERPRISE - Investment and enterprise development
- Strategic or commercial rationale.
- Business model, value drivers and dependencies.
- Financial or resource implications where relevant.
- Partnership, investment, acquisition or scale-up implications.
- Risks, scenarios and decision criteria.

---

## 4. Standard repository structure

Adapt this structure to the nature of the lab. Not every project needs code, but every project needs verifiable work products.

- README.md
- docs/00-executive-overview-en-fr.md
- docs/01-scope-and-assumptions-en-fr.md
- docs/02-frameworks-and-source-register-en-fr.md
- docs/03-methodology-and-architecture-en-fr.md
- docs/04-risk-and-limitations-en-fr.md
- docs/05-validation-and-evidence-en-fr.md
- docs/06-employment-application-en-fr.md
- docs/07-consulting-application-en-fr.md
- docs/08-doctoral-research-application-en-fr.md
- docs/09-institutional-enterprise-application-en-fr.md
- docs/10-executive-deliverables-en-fr.md
- docs/diagrams/ and docs/templates/ where useful
- src/, tests/, examples/ and reports/ where implementation warrants them

Do not create empty boilerplate files merely to satisfy the structure. A concise, complete document is preferable to hollow templates.

### Common quality gates

- Problem, scope, intended audience and non-goals are explicit.
- Door A/B relevance and all five pathway statuses are recorded.
- Sources are authoritative, dated where necessary and traceable.
- Assumptions, data provenance and limitations are visible.
- Architecture, analysis or methodology is reproducible.
- Tests and validation evidence match the claims.
- Sensitive information, credentials, personal data and client-confidential material are excluded.
- Executive summary and decision-oriented deliverables exist.
- English and French versions are substantively aligned.
- CI, formatting, tests and security checks pass where applicable.
- No claim exceeds the level of evidence actually obtained.

---

## 5. Repository master register

The following is the target scope for the existing 18 repositories and two proposed additions. Door labels indicate the main identity served. The pathway emphasis is not exclusive; all five pathways must still be assessed in each lab's applicability matrix.

| Lab | Repository | Door | Subject and target enhancement | Pathway emphasis |
|---|---|---|---|---|
| 01 | lab1-nis2-dora-risk-management | A | Evidence-based regulatory and enterprise risk assessment; control traceability; risk register; remediation governance; executive risk reporting. Door B support: regulatory exposure in cross-border operations. | EMP, CONSULT, INST; PHD supporting |
| 02 | lab2-multiframework-cloud-landing-zone | A | Reproducible cloud reference architecture; Terraform validation; identity, network, logging and security guardrails; cost and operational trade-offs. | EMP, CONSULT; PHD supporting |
| 03 | lab3-detection-response-reporting | A | Detection engineering, alert triage, incident playbooks, investigation evidence, SOC metrics and reporting. | EMP, CONSULT; PHD supporting |
| 04 | lab4-secure-devsecops-pipeline | A | Threat modelling, SAST/SCA/container scanning, secret controls, CI/CD gates and secure release evidence. Keep vulnerable fixtures isolated. | EMP, CONSULT; PHD supporting |
| 05 | lab5-zero-trust-iam | A | Identity lifecycle, RBAC, least privilege, service accounts, access reviews, privileged access and IAM assurance. | EMP, CONSULT; INST supporting |
| 06 | lab6-threat-intelligence-pipeline | A | Intelligence requirements, STIX/TAXII where appropriate, IOC lifecycle, provenance, confidence, expiry and operational intelligence reporting. | EMP, CONSULT, INST; PHD supporting |
| 07 | lab7-iso27001-lead-auditor | A | Audit programme, evidence register, sampling, control tests, findings, corrective action and management review. Door B: governance and internal-control assurance. | EMP, CONSULT, INST; PHD supporting |
| 08 | lab8-vulnerability-management | A | Risk-based prioritisation, exploitability, remediation SLAs, exception governance, risk acceptance and retesting. | EMP, CONSULT; PHD supporting |
| 09 | lab9-togaf-enterprise-architecture | A/B | Enterprise and business architecture, capability maps, target operating models, architecture decisions, transition roadmaps and organisational transformation. | EMP, CONSULT, INST, ENTERPRISE; PHD supporting |
| 10 | lab10-cyber-diplomacy-attribution | A/B | Evidence provenance, attribution confidence, legal and diplomatic context, international cyber norms and strategic decision briefs. Add geopolitical business context without diluting cyber diplomacy. | EMP, INST, PHD; CONSULT supporting |
| 11 | lab11-ot-ics-security-architecture | A | Industrial asset inventory, Purdue/IEC 62443 mapping, segmentation, safety constraints, threat scenarios and recovery. | EMP, CONSULT, INST, PHD |
| 12 | lab12-international-governance-expansion | B/A | International strategy, market selection, entry modes, country risk, legal/regulatory exposure, partnerships, operating models and expansion roadmap. | EMP, CONSULT, INST, ENTERPRISE, PHD |
| 13 | lab13-data-privacy-governance | A/B | Privacy accountability, processing inventory, DPIA, retention, international transfers and regulatory governance. | EMP, CONSULT, INST; PHD supporting |
| 14 | lab14-it-governance-program-management | A/B | IT and corporate governance, strategic alignment, portfolio prioritisation, investment oversight, programme delivery, budgets, KPIs and executive reporting. | EMP, CONSULT, INST, ENTERPRISE; PHD supporting |
| 15 | lab15-algorithmic-governance | A/B | Deterministic, explicit-rule governance only: decision rights, rule traceability, logs, change control, accountability and assurance. No automated decision systems or model-based decision systems. | EMP, CONSULT, INST, PHD; ENTERPRISE supporting |
| 16 | lab16-cloud-security-posture | A | Multi-account posture, drift detection, guarded remediation, exception handling, evidence and change assurance. | EMP, CONSULT; PHD supporting |
| 17 | lab17-software-supply-chain-security | A | SBOM lifecycle, dependency risk, provenance, signing, vulnerability gates and release attestations. | EMP, CONSULT, INST; PHD supporting |
| 18 | lab18-crisis-management | A/B | Cyber and enterprise crisis governance, scenario exercises, decision logs, communications, recovery objectives, lessons learned and improvement tracking. | EMP, CONSULT, INST, PHD; ENTERPRISE supporting |
| 19 | lab19-mergers-acquisitions-corporate-development (proposed) | B/A | M&A lifecycle: strategic rationale, target screening, commercial/financial/legal/tax/operational/HR/technology/cyber due diligence, valuation, deal structure, negotiation, post-merger integration and synergy realisation. | EMP, CONSULT, ENTERPRISE, INST; PHD |
| 20 | lab20-geopolitical-country-risk-intelligence (proposed) | B/A | Country and political risk, geopolitical exposure, sanctions and trade restrictions, macroeconomic and sovereign risk, strategic resources, supply-chain dependencies, scenario analysis and executive intelligence briefs. | EMP, CONSULT, INST, ENTERPRISE, PHD |

**Repositories 19 and 20 are planned additions, not existing repositories.** Their creation and publication require a separate repository-creation operation.

---

## 6. Door B subject coverage and INSEEC curriculum alignment

Use the published INSEEC MSc International Business Management curriculum as a subject reference, not as a claim of course completion, academic equivalence or ECTS credit. INSEEC notes that course examples can vary by campus and evolve over time.

Reference pages:
- https://www.inseec.com/programme/msc-international-business-management/
- https://www.inseec.com/en/program/msc-international-business-management/
- https://www.inseec.com/wp-content/uploads/sites/32/2026/04/Factsheet-courses-overview-2026-2027.pdf

### Subject-to-lab mapping

| Subject domain | Relevant labs | Required evidence or deliverable |
|---|---|---|
| International strategy and business development | 12, 14, 19, 20 | International strategy, market selection, business case, expansion roadmap |
| Geopolitics and political risk | 10, 12, 18, 20 | Country-risk profile, geopolitical scenario, exposure matrix, executive brief |
| Global finance and financial management | 12, 14, 19, 20 | Financial statement analysis, valuation, financial-risk analysis, budget and sensitivity model |
| Global macroeconomics | 12, 19, 20 | Macro assumptions, country comparison, scenario and sensitivity analysis |
| Global legal environment and international business law | 1, 7, 12, 13, 19, 20 | Jurisdictional and regulatory exposure matrix; legal review boundaries |
| International marketing and market research | 12, 19, 20 | Market sizing, segmentation, competitor analysis, positioning and go-to-market case |
| International trade, export strategy and export finance | 12, 19, 20 | Export-market case, trade-finance and payment analysis, contractual risk |
| International purchasing, sourcing and supply chains | 12, 17, 18, 20 | Supplier due diligence, sourcing strategy, dependency and resilience assessment |
| International negotiation and partnerships | 12, 14, 19 | Stakeholder map, negotiation plan, partnership evaluation and governance |
| International accounting and financial statements | 14, 19 | Financial analysis and documented assumptions |
| International HR and multicultural management | 9, 12, 14, 18, 19 | Organisation design, workforce transition, cultural and people-risk assessment |
| Change management and project management | 9, 12, 14, 18, 19 | Change impact, governance, programme plan, milestones and benefits tracking |
| Business ethics, CSR and responsible management | 7, 12, 14, 18, 19, 20 | Ethics and stakeholder assessment, accountability and sustainability considerations |
| Budget management and dashboards | 1, 12, 14, 19 | Budget model, KPI dashboard, variance and decision commentary |
| Applied research and research methodology | All relevant labs, particularly 9-15 and 18-20 | Research question, source register, design, methods, limitations and ethics |

### M&A is an explicit portfolio extension

M&A is included as a dedicated capability in Lab 19. It is not represented as a named module in the current public MSc IBM course list cited above. Its inclusion is a deliberate extension based on corporate-development and enterprise objectives.

### Excluded scope

Do not add prompt engineering, NLP/opaque automated decision systems, automated decision systems, opaque automated decision systems or model-based decision systems. Keep Lab 15 deterministic and rule-based. Where a source curriculum contains such modules, they are intentionally excluded from this portfolio's scope.

---

## 7. Doctoral research architecture

The portfolio preserves two non-automated decision systems doctoral directions.

### Door A research direction
Industrial and critical-infrastructure cybersecurity, OT/ICS security, cyber-physical resilience, cybersecurity governance in complex industrial organisations, cross-site risk management, continuity and recovery.

Candidate labs: 1, 3, 7, 8, 11, 16, 18, with 2, 4, 5, 6 and 17 as technical supporting evidence.

### Door B research direction
International business and expansion strategy, corporate and organisational governance, geopolitical risk and international investment, M&A and post-acquisition integration, organisational performance, international management and workforce well-being.

Candidate labs: 9, 12, 14, 15, 18, 19 and 20, with 10 and 13 as supporting evidence.

### Minimum research-readiness package for a selected lab
- Research problem and bounded research question.
- Search protocol and annotated source register.
- Conceptual/theoretical framework with cited sources.
- Proposed unit of analysis and research design.
- Qualitative, quantitative or mixed-method rationale.
- Data access and sampling requirements.
- Ethics, consent, confidentiality and data protection.
- Validity, reliability or trustworthiness considerations.
- Limitations and feasible contribution.
- Research proposal or working-paper outline.

Do not claim completed empirical research when only a desk study or proposed design exists. No automated decision systems-related research themes are in scope.

---

## 8. Consulting and enterprise asset architecture

Each lab supporting CONSULT or ENTERPRISE should identify the reusable assets it can legitimately produce.

### Door A examples
- ISO 27001 readiness and governance assessment.
- Cyber risk and regulatory exposure assessment.
- OT/ICS security architecture review.
- Cloud security posture assessment.
- IAM and privileged-access review.
- Incident response and crisis exercise.
- Third-party and software supply-chain risk assessment.

### Door B examples
- International market-entry assessment.
- Country and geopolitical risk assessment.
- M&A due diligence coordination framework.
- Corporate governance and operating-model review.
- International partnership assessment.
- Strategic planning and performance-management framework.
- Post-merger integration governance.

Each service definition must include: target client, problem, scope, method, inputs, deliverables, exclusions, assumptions, client duties, schedule logic, acceptance criteria, confidentiality and data-handling requirements, and pricing variables. Do not publish a fixed price until scope and delivery assumptions are established.

---

## 9. Execution sequence and dependencies

This is a gated programme, not a promise that 20 fully validated repositories can be completed in one uninterrupted pass.

### Phase 0 - Baseline and inventory
- Verify all 18 existing repositories, default branches, README files, documentation, tests, workflows, releases and outstanding workflow runs.
- Record existing capabilities and gaps before editing.
- Identify duplication and cross-repository dependencies.
- Preserve clean branch-based change control and pull-request review.

### Phase 1 - Portfolio-wide architecture
- Publish this master specification.
- Add a concise dual-track / five-pathway index to the profile portfolio.
- Add a consistent pathway matrix to each existing lab.
- Preserve existing project-specific technical scope and validated work.

### Phase 2 - Door B foundations
- Strengthen Labs 12, 14 and 9.
- Add M&A and geopolitical case-study repositories 19 and 20.
- Map INSEEC subject domains to concrete analytical outputs.

### Phase 3 - Door A flagship assurance
- Prioritise Labs 7, 1, 11, 3, 16 and 2.
- Validate reproducibility, tests, evidence, limitations and executive reporting.
- Distinguish local simulation from live deployment and independent assurance.

### Phase 4 - Supporting technical and governance depth
- Enhance Labs 4, 5, 6, 8 and 17.
- Enhance Labs 10, 13, 15 and 18 for cross-border, institutional, organisational and research applications.

### Phase 5 - Pathway packaging
- Produce separate Door A and Door B employment case studies.
- Produce separate EI service catalogues and consulting deliverable samples.
- Select doctoral research packages for each door.
- Prepare institutional and enterprise development case studies.
- Update the professional profile only after evidence exists.

### Completion gates
A lab is not complete merely because documentation has been added. Completion requires:
1. Scope and pathway mapping approved.
2. Subject-specific implementation or analysis completed.
3. Validation appropriate to the lab completed.
4. Claims and limitations reviewed.
5. Executive and pathway deliverables completed.
6. Bilingual consistency checked.
7. CI and relevant tests passed.
8. Pull request reviewed and merged under normal branch protections.

---

## 10. Portfolio-wide governance and reporting

Maintain a central register with these fields:

- Lab number and repository URL.
- Door A/B classification.
- Five pathway statuses.
- INSEEC subject domains where relevant.
- Research direction (A, B, both, none).
- Current baseline and maturity.
- Planned enhancements.
- Dependencies and blockers.
- Validation evidence and last verified commit.
- PR, CI and merge status.
- Outstanding limitations.
- Next action and priority.

Use evidence-based maturity labels:
- **Documented:** scope and method described.
- **Implemented:** artefact, code or analysis exists.
- **Tested:** defined tests or analytical checks pass.
- **Validated in context:** exercised in a stated environment or case with evidence.
- **Independently reviewed:** external reviewer and review scope documented.
- **Operationally adopted:** actual organisational use evidenced with permission.

Do not promote a lab to a higher maturity label without supporting evidence.

---

## 11. Definition of success

The portfolio succeeds when it can support, without conflating them:

- A coherent Door A senior executive / employee proposition.
- A coherent Door B international management / strategy proposition.
- Credible and scoped consulting offers for the EI and future enterprise.
- Research-ready materials for both non-automated decision systems doctoral directions.
- Institutional and international case studies.
- Corporate development, M&A and geopolitical analysis capabilities.
- Reproducible, technically sound evidence where implementation is claimed.
- Clear boundaries between prior professional experience, portfolio work, academic study and client delivery.

**This specification is the governing target architecture. It is not evidence that the planned work has already been completed.**
