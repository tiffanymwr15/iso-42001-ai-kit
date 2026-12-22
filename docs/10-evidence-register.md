# Evidence register: TicketScribe

**Document:** EVID-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Date:** 22 December 2026  
**Owner:** AI Governance Committee secretary  
**Next review:** 29 January 2027, when the last launch condition is due

An auditor asks one question about every control: can you show me? This register says where the proof is, who owns it, and what is still missing. The data is in [`data/evidence_register.csv`](../data/evidence_register.csv).

**Where this stands:** 18 items exist. 13 are still owed, one for each open action. **13 of the 36 applicable controls have no evidence today.** They point only to evidence that is owed, so an auditor would not accept them yet.

## What exists

| Status | Meaning |
| --- | --- |
| Current | Written and in use for this review |
| Draft | Written, not approved |
| Sample | A worked example on synthetic data. It shows how the step runs. It does not prove the step runs in real life. |

| ID | Evidence | Type | Clauses | Controls | Owner | Date | Review due | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EV-01 | [AI system inventory](01-ai-system-inventory.md) | Record | 4.3 | A.3.2, A.4.2, A.4.3, A.6.2.2, A.9.4 | Support Operations Manager | 2026-12-13 | Not set | Current |
| EV-02 | [EU AI Act classification note](02-eu-ai-act-classification.md) | Assessment | 4.1, 4.2 | None | AI Governance Committee secretary | 2026-12-13 | Not set | Current |
| EV-03 | [AI policy excerpt](03-ai-policy-excerpt.md) | Policy | 5.2 | A.2.2, A.2.3, A.2.4, A.3.3, A.6.1.2, A.7.6, A.9.2, A.10.3 | AI Governance Committee secretary | 2026-12-15 | 2027-03-15 | Current |
| EV-04 | [AIMS scope](04-aims-scope.md) | Scope | 4.1, 4.2, 4.3 | A.10.2 | AI Governance Committee secretary | 2026-12-15 | 2027-03-15 | Current |
| EV-05 | [AI system impact assessment](05-ai-system-impact-assessment.md) | Assessment | 6.1.4, 8.4 | A.5.2, A.5.3, A.5.4, A.5.5 | AI Governance Committee secretary | 2026-12-15 | 2027-03-15 | Current |
| EV-06 | [Risk register](06-risk-register.md) | Assessment | 6.1.2, 8.2 | None | AI Governance Committee secretary | 2026-12-21 | 2027-03-15 | Current |
| EV-07 | [Risk treatment plan](07-risk-treatment-plan.md) | Plan | 6.1.3, 8.3 | A.6.2.5 | AI Governance Committee secretary | 2026-12-22 | 2027-01-29 | Current |
| EV-08 | [Statement of Applicability](08-statement-of-applicability.md) | Record | 6.1.3 | None | AI Governance Committee secretary | 2026-12-22 | 2027-03-15 | Current |
| EV-09 | [Gap list and NIST AI RMF crosswalk](09-nist-ai-rmf-crosswalk.md) | Record | 6.1.3 | None | AI Governance Committee secretary | 2026-12-22 | 2027-03-15 | Current |
| EV-10 | [Monitoring procedure](13-monitoring-procedure.md) | Procedure | 9.1 | A.6.2.6, A.6.2.8, A.7.5, A.9.3 | AI Governance Committee secretary | 2026-12-22 | 2027-01-29 | Draft |
| EV-11 | [Synthetic log for the rehearsal](../data/synthetic/ticketscribe_log_2027-02.json) | Log | 9.1 | A.6.2.8 | Privacy lead | 2026-12-22 | Record | Sample |
| EV-12 | [Monthly monitoring report, rehearsal](../monitoring/monthly-report-2027-02.md) | Report | 9.1 | A.6.2.6 | Privacy lead | 2026-12-22 | Record | Sample |
| EV-13 | [Findings log, rehearsal](../monitoring/findings-review-log.csv) | Log | 9.1, 10.2 | A.6.2.6 | Privacy lead | 2026-12-22 | Record | Sample |
| EV-14 | [Internal audit checklist](11-internal-audit-checklist.md) | Audit | 9.2 | None | Internal auditor | 2026-12-22 | Record | Sample |
| EV-15 | [Internal audit report](11b-internal-audit-report-sample.md) | Audit | 9.2 | None | Internal auditor | 2026-12-22 | Record | Sample |
| EV-16 | [Corrective-action log](../data/corrective_actions.csv) | Log | 10.2 | None | AI Governance Committee secretary | 2026-12-22 | 2027-01-08 | Sample |
| EV-17 | [Management review minutes](12b-management-review-minutes-sample.md) | Minutes | 9.3 | None | AI Governance Committee secretary | 2026-12-22 | 2027-03-15 | Sample |
| EV-18 | [Readiness decision](00-readiness-decision.md) | Approval | 6.1.3, 8.1 | None | AI Governance Committee | 2026-12-22 | 2027-01-29 | Sample |

"Record" means the item is kept as it was and is not reviewed again. "Not set" means the document itself names no review date. The audit raised that as OB-01, and the dates shown for those two come from the Git history.

## What is still owed

Each row closes one action in the [treatment plan](07-risk-treatment-plan.md). When it arrives, add the date and the location, then close the action.

| ID | Action | Evidence | Controls | Owner | Due |
| --- | --- | --- | --- | --- | --- |
| EV-19 | T-01 | Filter specification, and test results on synthetic tickets | A.6.2.2, A.6.2.3, A.7.6 | Platform Engineering Lead | 2027-01-22 |
| EV-20 | T-02 | Test showing an Acme Health ticket is refused before any call to Supplier LLM-A | A.7.6 | Platform Engineering Lead | 2027-01-15 |
| EV-21 | T-03 | Signed terms, and a one-page split of who is responsible for what | A.10.2, A.10.3 | Privacy lead | 2027-01-29 |
| EV-22 | T-04 | Customer notice, and the list of contract obligations | A.8.5, A.10.4 | Privacy lead | 2027-01-29 |
| EV-23 | T-05 | Signed terms with both parties, or a recorded decision to keep the exclusion | A.10.4 | Privacy lead | 2027-02-26 |
| EV-24 | T-06 | Versioned template, and test results for clinical and injection cases | A.6.2.2, A.6.2.3 | Platform Engineering Lead | 2027-01-22 |
| EV-25 | T-07 | User guidance, checklist, and training record | A.4.6, A.8.2, A.9.2 | Support Operations Manager | 2027-01-29 |
| EV-26 | T-08 | Test report with pass marks, and the launch decision that cites it | A.6.2.4, A.6.2.5, A.7.4 | Platform Engineering Lead | 2027-01-29 |
| EV-27 | T-09 | Log design in the monitoring procedure, and an access list | A.6.2.8, A.7.5 | Privacy lead | 2027-01-22 |
| EV-28 | T-10 | Approved procedure with thresholds. The first monthly report follows launch. | A.6.2.6, A.9.3 | AI Governance Committee secretary | 2027-01-29 |
| EV-29 | T-11 | Incident procedure, and a record of one tabletop exercise | A.8.3, A.8.4 | Privacy lead | 2027-01-29 |
| EV-30 | T-12 | Resource record and technical documentation | A.4.2, A.4.4, A.4.5, A.6.2.7 | Platform Engineering Lead | 2027-02-26 |
| EV-31 | T-13 | Responsibility chart, concern log, and change process | A.3.2, A.3.3, A.6.1.2, A.6.1.3 | AI Governance Committee secretary | 2027-02-26 |

## Controls with no evidence today

A.4.4, A.4.5, A.4.6, A.6.1.3, A.6.2.3, A.6.2.4, A.6.2.7, A.7.4, A.8.2, A.8.3, A.8.4, A.8.5, A.10.4.

These are the 13 controls marked Planned in the [Statement of Applicability](08-statement-of-applicability.md). Another 14 are Partial: some evidence exists, and more is owed.
