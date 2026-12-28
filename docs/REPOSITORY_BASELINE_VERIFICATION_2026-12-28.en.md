# Repository Baseline Verification - 28 December 2026

## Purpose and assurance boundary

This is a time-stamped, read-only verification snapshot of the original 18 laboratory repositories, captured before Labs 19 and 20 were published as standalone repositories. It is historical baseline evidence, not the current portfolio inventory. It verifies repository visibility, default-branch README retrieval and the latest commit's GitHub Actions push-run result available through the connected GitHub integration. It is not a full technical audit, code review, penetration test, independent assessment, live deployment validation or confirmation of client/production outcomes.

## Portfolio-wide results

| Check | Result | Meaning |
|---|---:|---|
| Original laboratory repositories visible under tr-yann | 18/18 | All 18 named repositories were returned by the repository listing. |
| Default-branch README successfully retrieved | 18/18 | Each repository's README.md was fetched from its default branch. |
| Latest commit push quality workflow completed successfully | 18/18 | The newest commit returned by GitHub commit search for each repository had a completed, successful "Repository quality" workflow run. |
| Source-validation jobs | 18/18 | Every repository quality run returned a completed, successful source-validation job. |
| Secret-scan jobs | 18/18 | Every repository quality run returned a completed, successful secret-scan job. |
| Additional dedicated DevSecOps workflow | 1/18 | Lab 04 also returned a successful "Secure DevSecOps Pipeline" workflow run. |
| Live production or customer environment verified | 0 | No such claim is made by this snapshot. |
| Independent human review verified | 0 | CI success is not a substitute for independent review. |

## Repository-by-repository verification

| Lab | Repository | README | Latest push quality run |
| 01 | [lab1-nis2-dora-risk-management](https://github.com/tr-yann/lab1-nis2-dora-risk-management) | Retrieved | Completed - success |
| 02 | [lab2-multiframework-cloud-landing-zone](https://github.com/tr-yann/lab2-multiframework-cloud-landing-zone) | Retrieved | Completed - success |
| 03 | [lab3-detection-response-reporting](https://github.com/tr-yann/lab3-detection-response-reporting) | Retrieved | Completed - success |
| 04 | [lab4-secure-devsecops-pipeline](https://github.com/tr-yann/lab4-secure-devsecops-pipeline) | Retrieved | Completed - success |
| 05 | [lab5-zero-trust-iam](https://github.com/tr-yann/lab5-zero-trust-iam) | Retrieved | Completed - success |
| 06 | [lab6-threat-intelligence-pipeline](https://github.com/tr-yann/lab6-threat-intelligence-pipeline) | Retrieved | Completed - success |
| 07 | [lab7-iso27001-lead-auditor](https://github.com/tr-yann/lab7-iso27001-lead-auditor) | Retrieved | Completed - success |
| 08 | [lab8-vulnerability-management](https://github.com/tr-yann/lab8-vulnerability-management) | Retrieved | Completed - success |
| 09 | [lab9-togaf-enterprise-architecture](https://github.com/tr-yann/lab9-togaf-enterprise-architecture) | Retrieved | Completed - success |
| 10 | [lab10-cyber-diplomacy-attribution](https://github.com/tr-yann/lab10-cyber-diplomacy-attribution) | Retrieved | Completed - success |
| 11 | [lab11-ot-ics-security-architecture](https://github.com/tr-yann/lab11-ot-ics-security-architecture) | Retrieved | Completed - success |
| 12 | [lab12-international-governance-expansion](https://github.com/tr-yann/lab12-international-governance-expansion) | Retrieved | Completed - success |
| 13 | [lab13-data-privacy-governance](https://github.com/tr-yann/lab13-data-privacy-governance) | Retrieved | Completed - success |
| 14 | [lab14-it-governance-program-management](https://github.com/tr-yann/lab14-it-governance-program-management) | Retrieved | Completed - success |
| 15 | [lab15-algorithmic-governance](https://github.com/tr-yann/lab15-algorithmic-governance) | Retrieved | Completed - success |
| 16 | [lab16-cloud-security-posture](https://github.com/tr-yann/lab16-cloud-security-posture) | Retrieved | Completed - success |
| 17 | [lab17-software-supply-chain-security](https://github.com/tr-yann/lab17-software-supply-chain-security) | Retrieved | Completed - success |
| 18 | [lab18-crisis-management](https://github.com/tr-yann/lab18-crisis-management) | Retrieved | Completed - success |

Lab 04 additionally returned a completed, successful "Secure DevSecOps Pipeline" run, including its "Security Scans" job.

## Technical interpretation

1. The repository and CI checks establish a useful minimum level of continuity and automated quality assurance. They do not prove that every requirement in the advanced 20-lab programme is satisfied.
2. README retrieval is not a substitute for examining every source file, test, workflow, dependency, infrastructure module, diagram, source citation, bilingual deliverable or security boundary.
3. The portfolio still requires a deeper per-repository review of implementation quality, test coverage and failure paths, source freshness, licensing, dependency pinning, secret handling, least privilege, operational runbooks, evidence provenance, executive deliverables and English/French parity.
4. The status of each external integration remains bounded by the lab's own stated validation limits. A passing mock, simulator or CI test must not be described as a live deployment or operational effectiveness test.
5. The 18 repositories are the existing portfolio. Lab 19 and Lab 20 remain specifications/issues in the central repository; this snapshot does not claim that their standalone repositories have been created.

## Non-dilution and scope constraints

All future work must preserve existing advanced capabilities and add technical depth, analytical rigour, assurance quality, reproducibility or decision usefulness. No laboratory may be downgraded to an introductory tutorial. All decision logic must remain explicit, deterministic and rule-based. Lab 15 retains its defined scope. Lab 15 remains strictly deterministic and rule-based.

## Next assurance actions

- Conduct file-level reviews of each repository, including test and workflow contents, source registers, bilingual parity and operational boundaries.
- Review workflow job steps and security-scan outputs, not only the top-level conclusion.
- Validate selected integrations in isolated, authorised environments (AWS, Keycloak, MISP and OT/ICS simulation) and record exact evidence.
- Run a documented tabletop with participants for Lab 18.
- Obtain independent human review of architecture, code and governance deliverables.
- Complete customer/partner/field validation for the Lab 12 France-Côte d'Ivoire case.
- Create standalone Lab 19 and Lab 20 repositories once repository-creation permission is available through an authorised GitHub interface.

## Verification method

The connected GitHub integration was used to list repositories owned by `tr-yann`, fetch each `README.md` from its default branch, identify the latest commit in each repository, and retrieve push-triggered workflow runs for that commit. The verification is limited to the data returned by those operations on 28 December 2026.
