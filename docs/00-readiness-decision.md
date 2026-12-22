# Readiness decision: TicketScribe

**Document:** RDY-001  
**Organization:** Fabledesk (fictional)  
**Date:** 22 December 2026  
**Decided by:** AI Governance Committee  
**Next check:** 29 January 2027

## Decision: launch with conditions

**Do not launch today.** TicketScribe can launch when all ten conditions below are closed with evidence. None is closed yet.

**Why not "not ready"?** The use is sound: an engineer decides, the EU AI Act note finds it is not high-risk, and every high risk has a treatment that can be tested.

**Why not "ready"?** Six of eight risks are high. The worst is PHI from Acme Health tickets reaching the supplier (R-08, scored 15). Nothing in the product stops that today.

## The ten conditions

| ID | Condition | Risk | Owner | Due | Evidence that closes it | Also needs |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | Filter personal data and credentials before send | R-01, R-02 | Platform Engineering Lead | 2027-01-22 | Filter specification, and test results on synthetic tickets | CA-01 |
| T-02 | Keep every Acme Health ticket out, so PHI is not sent | R-08 | Platform Engineering Lead | 2027-01-15 | Test showing an Acme Health ticket is refused before any call to Supplier LLM-A | CA-01, CA-02 |
| T-03 | Agree written terms with Supplier LLM-A | R-01, R-05, R-08 | Privacy lead | 2027-01-29 | Signed terms, and a one-page split of who is responsible for what | None |
| T-04 | Tell customers, and record what their contracts require | R-01 | Privacy lead | 2027-01-29 | Customer notice, and the list of contract obligations | None |
| T-06 | Write a prompt template that refuses clinical requests and labels AI output | R-03, R-06 | Platform Engineering Lead | 2027-01-22 | Versioned template, and test results for clinical and injection cases | CA-01 |
| T-07 | Train engineers to review every suggestion before using it | R-03, R-04, R-06 | Support Operations Manager | 2027-01-29 | User guidance, checklist, and training record | None |
| T-08 | Test on synthetic tickets against agreed pass marks | R-01, R-02, R-03, R-05, R-06 | Platform Engineering Lead | 2027-01-29 | Test report with pass marks, and the launch decision that cites it | CA-01 |
| T-09 | Set log contents, retention, and access | R-07 | Privacy lead | 2027-01-22 | Log design in the monitoring procedure, and an access list | CA-02 |
| T-10 | Approve the monitoring procedure | R-01, R-02, R-04, R-07 | AI Governance Committee secretary | 2027-01-29 | Approved procedure with thresholds. The first monthly report follows launch. | CA-01, CA-03 |
| T-11 | Write and rehearse the incident steps | R-02, R-08 | Privacy lead | 2027-01-29 | Incident procedure, and a record of one tabletop exercise | None |

**"Also needs"** points to a corrective action from the [internal audit](11b-internal-audit-report-sample.md). A rehearsal showed that T-01 and T-02, as written, would still let some personal data and PHI through. Those conditions cannot close until the corrective action does.

## Rules

1. All ten close, or TicketScribe does not launch. There is no partial launch.
2. If a condition is late, the launch moves. The condition stays.
3. If Supplier LLM-A will not sign terms, the answer becomes "not ready".
4. Acme Health tickets stay out after launch, until T-05 is closed and R-08 is scored again.
5. After launch, one confirmed PHI prompt pauses TicketScribe the same day.

## What this rests on

[Impact assessment](05-ai-system-impact-assessment.md), [risk register](06-risk-register.md), [treatment plan](07-risk-treatment-plan.md), [Statement of Applicability](08-statement-of-applicability.md), [evidence register](10-evidence-register.md), [monitoring rehearsal](../monitoring/monthly-report-2027-02.md), and [management review](12b-management-review-minutes-sample.md).

## Approval

| Decision | By | Date | Result |
| --- | --- | --- | --- |
| Launch | AI Governance Committee | 22 December 2026 | With conditions. Not cleared to launch today. |
| Risk left after treatment | Support Operations Manager | 21 December 2026 | Accepted in principle. It takes effect for a risk only when its conditions are closed. |

The approvers are roles at a fictional company. No real person has approved this. It is a readiness decision, not a certificate.
