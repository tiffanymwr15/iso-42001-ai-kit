# Management review minutes: 22 December 2026 (sample)

**Document:** MR-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Template:** [MR-000](12-management-review-template.md)

**Outcome: launch with conditions. TicketScribe does not launch today.** The committee made five decisions, each with an owner and a date.

> **This is a sample.** The roles are fictional and no real meeting took place. The monitoring figures come from a rehearsal on a synthetic log dated February 2027.

## Meeting

| Item | Entry |
| --- | --- |
| Chair | AI Governance Committee chair |
| Present | Support Operations Manager, Privacy lead, Platform Engineering Lead, AI Governance Committee secretary |
| For the audit item only | Internal auditor |
| Papers read | [Monitoring report](../monitoring/monthly-report-2027-02.md), [audit report](11b-internal-audit-report-sample.md), [risk register](06-risk-register.md), [treatment plan](07-risk-treatment-plan.md), [evidence register](10-evidence-register.md) |

## Inputs

**1. Earlier actions.** None. This is the first review.

**2. Changes outside and inside.** No change since the scope was written on 15 December 2026. Supplier LLM-A has not agreed terms yet, so its retention and training rules are still unknown.

**3. What interested parties need.** No complaint or request has come in. Customers have not been told about TicketScribe, so silence is not agreement. T-04 covers the notice.

**4. Nonconformities and corrective actions.** Three minor nonconformities, all opened today. None is closed. There is no trend yet.

**5. Monitoring results.** The rehearsal broke three of five limits.

| What is measured | Limit | Result |
| --- | --- | --- |
| Prompts with a confirmed credential | 0 | 2, outside limit |
| Prompts with confirmed PHI | 0 | 1, outside limit |
| Prompts with confirmed personal data | 2% or less | 5%, outside limit |
| Use outside business hours | 10% or less | 9%, within limit |
| Review checklist completed | 95% or more | 96%, within limit |

11 findings are open in the sample log. The Privacy lead noted that trust-agent found 7 of the 12 planted problems, the manual read found 3, and both missed 2. The committee agreed that monitoring is a backstop. It does not replace the filter.

**6. Audit results.** AF-01: rehearsal fixes are not in the treatment plan. AF-02: some documents do not match each other. AF-03: the objectives cannot be measured. OB-01: two documents name no owner or review date. The committee accepted all of them.

**7. Ideas for improvement.** The reviewer proposed weekly reviews for the first three months. The PHI prompt in the rehearsal waited 16 days to be found.

## Decisions

| ID | Decision | Why | Owner | Due |
| --- | --- | --- | --- | --- |
| MR-01 | Accept all seven rehearsal fixes and write them into the treatment plan. This is CA-01. | T-01 and T-02 must cover the paths that leaked in the rehearsal. | AI Governance Committee secretary | 2027-01-08 |
| MR-02 | The stricter Acme Health rule wins. Change the policy to match, and fix the other mismatches. This is CA-02. | Engineers read the policy, not the plan. | AI Governance Committee secretary | 2027-01-08 |
| MR-03 | Do not approve the monitoring procedure yet. Bring it back with weekly reviews added, and with the objectives from CA-03. | A monthly check is too slow for PHI. | AI Governance Committee secretary | 2027-01-29 |
| MR-04 | Launch with conditions. Check all ten conditions together before any launch. | The benefits are real, and every high risk has a treatment that can be tested. | AI Governance Committee | 2027-01-29 |
| MR-05 | Confirm that the Privacy lead has time for four launch conditions and the reviews, or name someone to share them. | Four of ten conditions sit with one role, all due within eight days. | Support Operations Manager | 2027-01-08 |

MR-01 and MR-02 change the management system. MR-05 is about resources. The full launch decision is in the [readiness memo](00-readiness-decision.md).

## Close

**Is the management system suitable, adequate, and effective?** Suitable: yes. Adequate: not yet, because 13 controls have no evidence. Effective: too early to tell, because nothing is running.

**Next review:** 15 March 2027, or sooner if a launch condition is missed.
