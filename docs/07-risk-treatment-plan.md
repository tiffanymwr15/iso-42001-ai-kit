# AI risk treatment plan: TicketScribe

**Document:** RTP-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Date:** 21 December 2026, updated 22 December 2026  
**Owner:** AI Governance Committee secretary  
**Next review:** 29 January 2027, when the last launch condition is due

This plan covers clause 6.1.3. It says what Fabledesk will do about each risk in the [risk register](06-risk-register.md), who does it, and by when. The controls behind the actions are justified in the [Statement of Applicability](08-statement-of-applicability.md). The data is in [`data/treatment_actions.csv`](../data/treatment_actions.csv).

**Where this stands:** 13 actions, none closed. T-09 and T-10 are in progress: the [monitoring procedure](13-monitoring-procedure.md) is drafted and waits for approval. 10 actions must close before launch. The decision is still **do not launch**.

**Change coming:** the [internal audit](11b-internal-audit-report-sample.md) found seven fixes from the monitoring rehearsal that this plan does not carry. Corrective action CA-01 adds them to T-01, T-02, T-06, T-08, and T-10 by 8 January 2027. The wording below has not changed yet.

## Before launch

| ID | Action | Risks | Owner | Due | Evidence that closes it |
| --- | --- | --- | --- | --- | --- |
| T-01 | Build a filter that runs before send. It removes email addresses, phone numbers, and account contact names. It blocks the ticket when it finds a credential it cannot remove. | R-01, R-02 | Platform Engineering Lead | 2027-01-22 | Filter specification, and test results on synthetic tickets |
| T-02 | Exclude every Acme Health ticket at the account level, whether or not it quotes PHI. The exclusion stays until T-05 is closed and R-08 is scored again. | R-08 | Platform Engineering Lead | 2027-01-15 | Test showing an Acme Health ticket is refused before any call to Supplier LLM-A |
| T-03 | Agree written terms with Supplier LLM-A: how long prompts are kept, no training on prompts, notice before a model change, and notice of an incident. | R-01, R-05, R-08 | Privacy lead | 2027-01-29 | Signed terms, and a one-page split of who is responsible for what |
| T-04 | Tell customers that ticket text can go to Supplier LLM-A, what is removed first, and how to object. Record which customer contracts require that notice. | R-01 | Privacy lead | 2027-01-29 | Customer notice, and the list of contract obligations |
| T-06 | Write the prompt template so it refuses clinical requests, treats ticket text as untrusted content, and labels the output as AI-generated. | R-03, R-06 | Platform Engineering Lead | 2027-01-22 | Versioned template, and test results for clinical and injection cases |
| T-07 | Train Tier 1 and Tier 2 engineers and give them a short review checklist. State in writing that acceptance rate is not a performance measure. | R-03, R-04, R-06 | Support Operations Manager | 2027-01-29 | User guidance, checklist, and training record |
| T-08 | Test TicketScribe on synthetic tickets before launch, with pass marks agreed first. Include thin and badly written tickets. Run the same test again when Supplier LLM-A changes the model. | R-01, R-02, R-03, R-05, R-06 | Platform Engineering Lead | 2027-01-29 | Test report with pass marks, and the launch decision that cites it |
| T-09 | Set what the prompt and output log keeps, for how long, and who can read it. Store the ticket ID with each entry so a prompt can be traced to its ticket. | R-07 | Privacy lead | 2027-01-22 | Log design in the monitoring procedure, and an access list |
| T-10 | Approve the monitoring procedure, then review the log every month with trust-agent and a named reviewer. | R-01, R-02, R-04, R-07 | AI Governance Committee secretary | 2027-01-29 | Approved procedure with thresholds. The first monthly report follows launch. |
| T-11 | Write the incident steps for a credential or PHI that was sent: contain it, rotate the secret, tell the customer, tell the supplier. Give customers a way to report harm from a suggestion. | R-02, R-08 | Privacy lead | 2027-01-29 | Incident procedure, and a record of one tabletop exercise |

## After launch

These do not hold up launch. T-05 can wait only because T-02 keeps Acme Health tickets out.

| ID | Action | Risks | Owner | Due | Evidence that closes it |
| --- | --- | --- | --- | --- | --- |
| T-05 | Agree written terms with Acme Health that cover PHI in tickets, matched by terms with Supplier LLM-A. If either party will not sign, the exclusion in T-02 becomes permanent. | R-08 | Privacy lead | 2027-02-26 | Signed terms with both parties, or a recorded decision to keep the exclusion |
| T-12 | Record the resources TicketScribe depends on (model version, API region, tooling, hosting) and write its technical documentation. | R-05 | Platform Engineering Lead | 2027-02-26 | Resource record and technical documentation |
| T-13 | Publish a responsibility chart, open the concern log, and write the objectives and change process for the integration work. | R-03, R-04 | AI Governance Committee secretary | 2027-02-26 | Responsibility chart, concern log, and change process |

## The choice on Acme Health

R-08 is the highest score in the register. Fabledesk could try to detect PHI and remove it, but a reason for visit is ordinary prose, and a pattern filter will miss it.

So the plan avoids the risk at launch. TicketScribe does not read Acme Health tickets at all. This is stricter than the [policy excerpt](03-ai-policy-excerpt.md), which would allow an Acme ticket once the PHI is removed. The cost is that engineers get no help from TicketScribe on those tickets.

Signed terms do not lift the exclusion on their own. R-08 is scored again first, because terms change who is responsible and do not make the text less sensitive.

## Approval

| Decision | By | Date | Result |
| --- | --- | --- | --- |
| Treatment plan | Support Operations Manager | 21 December 2026 | Approved |
| Risk at today's scores | Support Operations Manager | 21 December 2026 | **Not accepted.** Six risks are high. |
| Risk at the target scores | Support Operations Manager | 21 December 2026 | Accepted in principle. It takes effect for a risk only when its launch conditions are closed with evidence. |
| Launch | AI Governance Committee | 22 December 2026 | With conditions. Not cleared to launch today. See the [readiness decision](00-readiness-decision.md). |

The approvers are roles at a fictional company. No real person has approved this plan.

If a launch condition is late, launch moves. The condition does not turn into an after-launch action without a new entry in this table.
