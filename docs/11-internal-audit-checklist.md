# Internal audit checklist: TicketScribe

**Document:** AUD-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Audit date:** 22 December 2026  
**Auditor:** Internal auditor

This checklist supports clause 9.2. The questions are in my own words and do not quote the standard. The result is written up in the [audit report](11b-internal-audit-report-sample.md).

## The audit

- **Scope:** the management system around TicketScribe, before launch.
- **Measured against:** ISO/IEC 42001 clauses 4 to 10, the applicable Annex A controls, and Fabledesk's own [AI policy excerpt](03-ai-policy-excerpt.md).
- **Method:** read the documents, then follow a sample from one to the next. No interviews and no live system, because TicketScribe has not launched.
- **Not audited:** clause 9.2, because an auditor cannot check their own audit, and clause 9.3, because the first management review comes after this audit.
- **How often:** once a year, and again before a new AI system launches.

## How results are graded

| Result | Meaning |
| --- | --- |
| Conformity | The evidence answers the question |
| Major nonconformity | A requirement is missing or has broken down, and nobody has a plan for it |
| Minor nonconformity | A lapse in something that otherwise works |
| Observation | Not a failure yet, and likely to become one |
| Not in place yet | The gap is known, and an open action covers it. It counts as a gap, not as a pass. |

## Questions and results

| Requirement | Question | Evidence expected | Evidence found | Result |
| --- | --- | --- | --- | --- |
| 4.1, 4.2 | Has Fabledesk written down the issues and the people that affect this system? | Context and interested parties | Both are in the scope statement, including climate change | Conformity |
| 4.3 | Are the boundaries written, with reasons for what is left out? | Scope statement | AIMS-SCOPE-001 lists what is in and what is out, with reasons | Conformity |
| 5.2, A.2.2, A.2.3 | Is there an AI policy, and do the other documents agree with it? | Policy, and documents that match it | Policy exists and is approved. Two of its rules do not match later documents | Minor nonconformity, AF-02 |
| 5.3, A.3.2 | Does each person know what they own? | Named owners and a responsibility chart | Every risk, action, and control has an owner. No chart yet | Not in place yet, T-13 |
| 6.1.2 | Are risks scored the same way each time, and does each have an owner? | Risk register with a scale | Eight risks on one scale. All eight have owners | Conformity |
| 6.1.3 | Does each risk have a treatment, and did management approve the plan? | Treatment plan, SoA, and approval | Plan approved on 21 December 2026. Fixes found in the rehearsal are not in it | Minor nonconformity, AF-01 |
| 6.1.3, A.7.2, A.7.3 | Are excluded controls justified by a fact I can check? | SoA reasons that match other records | The scope confirms that Fabledesk trains no model. The SoA also cites the inventory for that, and the inventory does not say it | Minor nonconformity, AF-02 |
| 6.1.4, A.5.2 to A.5.5 | Were effects on people and society assessed before launch? | Impact assessment | Seven impacts scored, with triggers to reopen | Conformity |
| 6.2, A.6.1.2, A.9.3 | Are there AI objectives, and can anyone tell if they are met? | Objectives with a measure, an owner, and a date | The scope names five principles as the objectives. None has a target, an owner, or a date | Minor nonconformity, AF-03 |
| 7.2, A.4.6 | Are the people who review suggestions trained to do it? | Training record | None yet | Not in place yet, T-07 |
| 7.5 | Are documents identified, dated, owned, and kept under version control? | Document headers and history | Git holds the history. The inventory and the EU AI Act note name no owner or review date for the document | Observation, OB-01 |
| 8.1, A.6.2.4 | Was the system tested against agreed pass marks? | Test report | None yet | Not in place yet, T-08 |
| 9.1, A.6.2.6 | Is monitoring planned, with limits and a named reviewer? | Procedure and a report | Drafted and rehearsed. Not approved, and nothing is live | Not in place yet, T-10 |
| 10.2 | Does a problem get an owner, a due date, and a follow-up? | Findings log | All 11 open findings have an owner and a due date. The wider fixes stop there | Minor nonconformity, AF-01 |
| A.10.2, A.10.3 | Are the supplier's duties agreed in writing? | Signed terms | None yet | Not in place yet, T-03 |

**Totals:** 4 conformity, 5 rows with a minor nonconformity (three findings, because AF-01 and AF-02 each appear twice), 1 observation, 5 not in place yet, no major nonconformity.

To use this again, keep the first three columns and clear the last two.
