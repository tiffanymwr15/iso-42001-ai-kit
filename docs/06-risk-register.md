# AI risk register: TicketScribe

**Document:** RISK-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Date:** 21 December 2026  
**Owner:** AI Governance Committee secretary  
**Next review:** Before any launch decision, and on 15 March 2027 at the latest

This is the risk assessment record for clause 6.1.2. It takes the impacts from the [impact assessment](05-ai-system-impact-assessment.md) and adds two program risks, R-05 and R-07. The actions are in the [treatment plan](07-risk-treatment-plan.md). The full record, with controls and action IDs, is [`data/risk_register.csv`](../data/risk_register.csv).

**Where this stands:** eight risks, all open. Six are high today, and no treatment is built. Each high risk holds up launch until its score drops or a named manager accepts it in writing.

## How risks are scored

Likelihood and impact are each 1 to 5, and the score is the product. The scale is the one in the impact assessment, so a score means the same thing in both documents.

| Score | Level | What it means for launch |
| --- | --- | --- |
| 1 to 4 | Low | Note it. |
| 5 to 9 | Medium | Can remain at launch if the owner accepts it. |
| 10 to 15 | High | A launch condition, until it drops or a named manager accepts it in writing. |
| 16 to 25 | Severe | Do not launch. |

These numbers are judgments about a fictional system before launch. They are not measured rates. When a risk covers more than one impact, it takes the highest score.

## The register

"Today" is the score with what exists now. "Target" is the score expected once the actions are done and checked. A target is a forecast, not a result.

| ID | Risk | Who is affected | Impacts | L | I | Inherent | Option | Owner | Last action due | Today | Target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | **Personal data sent to the supplier.** Customer personal data in a ticket is sent to Supplier LLM-A and kept or reused there. | Customers and other people named in tickets | I-01 | 4 | 3 | 12 high | Modify | Privacy lead | 2027-01-29 | 12 high | 6 medium |
| R-02 | **Credentials exposed.** A credential pasted into a ticket reaches Supplier LLM-A or comes back in a suggestion. | The customer whose secret it is | I-05 | 2 | 5 | 10 high | Modify | Platform Engineering Lead | 2027-01-29 | 10 high | 5 medium |
| R-03 | **Wrong fix applied.** A confident but wrong suggestion is applied and a customer loses data or time. This includes a clinical answer that someone acts on. | Customers, people who rely on their workspace, and Acme patients | I-03, I-06 | 3 | 4 | 12 high | Modify | Support Operations Manager | 2027-02-26 | 12 high | 8 medium |
| R-04 | **Engineers stop checking.** Engineers, especially new ones, come to rely on suggestions and stop checking them. | Support engineers and, through them, customers | I-04 | 4 | 3 | 12 high | Modify | Support Operations Manager | 2027-02-26 | 12 high | 9 medium |
| R-05 | **Supplier changes the model.** Supplier LLM-A changes the model and the quality or behaviour of suggestions shifts without Fabledesk noticing. | Support engineers and customers | None | 3 | 3 | 9 medium | Modify | Platform Engineering Lead | 2027-02-26 | 9 medium | 6 medium |
| R-06 | **Prompt injection.** Text in a ticket is crafted to change the assistant's behaviour, and the engineer follows the result. | Customers | I-08 | 2 | 3 | 6 medium | Modify | Platform Engineering Lead | 2027-01-29 | 6 medium | 6 medium |
| R-07 | **Prompt log overexposed.** The prompt and output log is kept too long or read by too many people. | Everyone whose data is in a prompt | None | 3 | 4 | 12 high | Modify | Privacy lead | 2027-01-29 | 12 high | 8 medium |
| R-08 | **PHI sent to the supplier.** PHI quoted from an Acme Health ticket is sent to Supplier LLM-A. | Acme patients | I-02 | 3 | 5 | 15 high | Avoid at launch | Privacy lead | 2027-02-26 | 15 high | 5 medium |

## Why each target is what it is

| ID | Reason |
| --- | --- |
| R-01 | The filter catches patterned data such as emails and phone numbers. A name in free text can still get through. |
| R-02 | A block before send makes this rare. The harm stays serious if it happens. |
| R-03 | Review and a refusing template lower the odds. Nothing here makes the model correct. |
| R-04 | Training helps, but habit is strong. This one stays under watch. |
| R-05 | Notice plus a repeat test catches announced changes. An unannounced change is still possible. |
| R-06 | The score does not move. The template and guidance are sensible, but there is no evidence yet that they lower the odds. |
| R-07 | A set retention period and an access list lower the odds. The log still holds sensitive text. |
| R-08 | Acme Health tickets are excluded entirely, so the path is closed unless the exclusion fails. |

## Notes on the list

- **R-05 and R-07 have no impact ID.** They are risks to the program: a supplier change, and the log Fabledesk creates for itself.
- **I-07 is not here.** The energy used by model calls was noted in the impact assessment and is not a launch condition.
- **trust-agent finds, it does not prevent.** It reviews a log after the prompt was sent. It can spot an email address or a credential pattern. It does not read clinical narrative, and it does not know whether a fix is right. No target above depends on it alone.

## What reopens this register

- Any trigger in the impact assessment
- An action that is late, or that fails its test
- A monthly review that finds a risk not listed here
- A request to lift the Acme Health exclusion
