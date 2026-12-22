# Internal audit report: TicketScribe (sample)

**Document:** AUD-001-R  
**Organization:** Fabledesk (fictional)  
**Audit date:** 22 December 2026  
**Auditor:** Internal auditor  
**Sent to:** AI Governance Committee

**Result: three minor nonconformities and one observation. TicketScribe should not launch until all three are corrected,** because each one affects what the launch conditions have to prove.

> **This is a sample.** The company and the auditor are fictional. The findings are not staged: they are real gaps in this kit's documents, and you can check each one with the links below.

## Independence

At Fabledesk, the internal auditor reports outside the support, platform, and privacy teams. They own no risk, action, or control for TicketScribe, and they wrote none of the documents.

In this repo, one person wrote both the documents and the audit. That is not independence, and a real audit would need someone else.

## Findings

### AF-01: What the rehearsal taught did not reach the treatment plan

**Grade:** minor nonconformity. **Against:** clauses 6.1.3 and 10.2.

The [monitoring rehearsal](../monitoring/monthly-report-2027-02.md) found weaknesses in the planned controls. Seven fixes came out of it. The [treatment plan](07-risk-treatment-plan.md) carries none of them.

| Source | Fix | Action that lacks it |
| --- | --- | --- |
| Reviewer notes, 1 | Run the filter on attached logs and the engineer's note | T-01 |
| Reviewer notes, 2 | Exclude Acme Health text by content and sender, not only by account | T-02 |
| Reviewer notes, 3 | Review weekly for the first three months | T-10 |
| Reviewer notes, 4 | Score the R-08 target again | T-02 |
| Finding F-003 | Block credentials in the output too | T-01 |
| Finding F-016 | Warn on any step that deletes data | T-06 |
| Finding F-017 | Add the injection text to the test set | T-08 |

**Why it matters:** T-01 and T-02 could both close, with evidence, while the paths that leaked in the rehearsal stay open.

### AF-02: Some documents do not match each other

**Grade:** minor nonconformity. **Against:** clauses 5.2 and 6.1.3, and Annex A.2.3.

| Topic | One document says | Another says |
| --- | --- | --- |
| Acme Health tickets | [Policy excerpt](03-ai-policy-excerpt.md): allowed once the PHI is removed | [Treatment plan](07-risk-treatment-plan.md): all excluded, whether or not they quote PHI |
| Who reads the prompt log | [Policy excerpt](03-ai-policy-excerpt.md): only the reviewer | [Monitoring procedure](13-monitoring-procedure.md): also the Platform Engineering Lead, one event at a time |
| No model training (A.7.2) | [Statement of Applicability](08-statement-of-applicability.md): the inventory records it | [Inventory](01-ai-system-inventory.md): does not mention it. The [scope](04-aims-scope.md) does. |

**Why it matters:** an engineer who follows the policy would send a ticket that the plan forbids. The treatment plan already admits it is stricter. Nobody updated the policy. The A.7.2 exclusion is still sound, because the scope supports it. Only the reference is wrong.

### AF-03: The AI objectives cannot be measured

**Grade:** minor nonconformity. **Against:** clause 6.2 and Annex A.9.3.

The [scope statement](04-aims-scope.md) names five policy principles as the objectives. "Prompts stay small" is a good rule, but it has no target, no owner, and no date. T-13 covers objectives for the build. Nothing covers objectives for use.

**Why it matters:** the management review cannot say whether the objectives were met.

### OB-01: Two documents name no owner or review date

**Grade:** observation. **Against:** clause 7.5.

The [inventory](01-ai-system-inventory.md) and the [EU AI Act note](02-eu-ai-act-classification.md) say when to reopen them. They do not name who looks after the document, or when it is next due. CA-02 covers this.

## What works

- **Links hold.** I followed R-02, R-03, and R-08 from impact to action to control to NIST outcome. None was broken.
- **Scores are consistent.** All eight risks use one scale, and none is scored lower than the impact behind it.
- **Gaps are declared.** Five checklist rows are not in place yet, and each one already has an action, an owner, and a date.

## Corrective actions

The data is in [`data/corrective_actions.csv`](../data/corrective_actions.csv).

| ID | Finding | Root cause | Action | Owner | Due | How it is verified | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CA-01 | AF-01 | The monitoring procedure tells the reviewer to record a decision and an action. It has no step that sends a wider fix to the treatment plan. | Write the seven rehearsal fixes into T-01, T-02, T-06, T-08, and T-10, score the R-08 target again, and add the missing step to the monitoring procedure. | AI Governance Committee secretary | 2027-01-08 | The internal auditor reads the five actions, the R-08 score, and the new step. | Open |
| CA-02 | AF-02 | Documents were written in order, and no step checks an earlier one when a later one changes. | Match the policy excerpt to the treatment plan on Acme Health and to the monitoring procedure on log access. State in the inventory that Fabledesk trains no model. Add an owner and a review date to the inventory and the EU AI Act note. Make a changed plan or procedure trigger a policy review. | AI Governance Committee secretary | 2027-01-08 | The internal auditor compares the changed documents line by line. | Open |
| CA-03 | AF-03 | The scope statement treats the policy principles as objectives. Nobody was asked to turn them into something that can be measured. | Write three to five AI objectives, each with a measure, a target, an owner, and a date. Use the monitoring limits where they fit. | Support Operations Manager | 2027-01-29 | The internal auditor checks each objective for a measure, a target, an owner, and a date. | Open |

The auditor closes each one after checking it. The owner cannot close their own.

## Limits of this audit

It read documents only. It cannot say whether controls work in practice, because none is running. It is an internal audit of one system, not a certification audit.
