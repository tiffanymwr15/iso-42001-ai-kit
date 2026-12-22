# AI system impact assessment: TicketScribe

**Document:** AIA-001  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Organization:** Fabledesk (fictional)  
**Date:** 15 December 2026  
**Assessed by:** AI Governance Committee secretary  
**Reviewed by:** Privacy lead, for the data impacts. Platform Engineering Lead, for the technical description.  
**Accepted for the business by:** Support Operations Manager  
**Next review:** Before any launch decision, and on 15 March 2027 at the latest

This assessment is the record required by clause 6.1.4 and by Annex A.5.2, A.5.3, A.5.4, and A.5.5. A.5.2 is the process. A.5.3 is this document, kept for the period below. A.5.4 and A.5.5 are the people and society sections. It looks at people and at society. It is an input to the risk assessment. Risk IDs below point to the [risk register](06-risk-register.md), written on 21 December 2026. This file does not quote the standard, and it is not a legal opinion.

Fabledesk will keep this record while TicketScribe is in scope, and for 24 months after it leaves scope. That period matches the ticket-store retention in the privacy inventory. It is a company rule, not a statute.

## Process

Annex A.5.2 asks for a process, not a one-off essay. Fabledesk's process for this system is:

1. Describe the intended use from the inventory, including who is left out on purpose.
2. Name the people and groups who can be affected, including by foreseeable misuse.
3. Judge each impact for how often it could happen and how serious it would be, on the scale below.
4. Record what is already in place, what is still a condition of launch, and what remains.
5. Feed the result into the risk register. Do not launch while a severe residual impact is still open.
6. Redo the assessment before launch, when the intended use changes, when Supplier LLM-A changes the model or the prompt terms, and at the quarterly policy review if nothing else has forced it sooner.

The technical and legal setting is the one in the [scope](04-aims-scope.md): an internal tool at a help-desk company, EU personal data possible in tickets, and PHI possible in Acme Health tickets. The [EU AI Act note](02-eu-ai-act-classification.md) is part of that setting. TicketScribe is not assessed here as a medical device.

## Scale

Likelihood and severity are each 1 to 5. The score is the product.

| Score | Reading |
| --- | --- |
| 1 to 4 | Low. Note it. |
| 5 to 9 | Medium. Owner and a treatment, can remain at launch if the owner accepts it in the risk register. |
| 10 to 15 | High. A launch condition until it drops or a named manager accepts the residual in writing. |
| 16 to 25 | Severe. Do not launch. |

The risk register will reuse these scores. It may add a complexity factor. It may not silently lower a score that this assessment marked high.

## Intended use

An engineer opens a Fabledesk ticket, including a ticket from Acme Health. TicketScribe returns a summary, suggested causes, and suggested fix steps. The engineer writes any reply and takes any action.

Foreseeable misuse, which this assessment also covers:

- The engineer sends the suggestion to the customer without checking it
- The engineer asks the assistant about a patient's care, using details quoted from an Acme ticket
- A manager uses prompts or acceptance rates to judge an engineer's performance
- Ticket text is written to steer the model (prompt injection)

## Who is affected

| Who | How they meet TicketScribe |
| --- | --- |
| Tier 1 and Tier 2 support engineers | They are the users. A junior engineer is the person most likely to trust a fluent suggestion. |
| Fabledesk customers other than Acme | Their names, emails, and ticket text can be copied into a prompt. A bad fix can affect their workspace. |
| Acme Health, as a customer | Its staff open the tickets. A bad fix can affect Acme's workspace. |
| Acme's patients | Only when a ticket quotes them. They do not use TicketScribe. They can still be harmed if PHI is sent to Supplier LLM-A, or if a suggestion is treated as clinical advice. |
| People downstream of a fix | Coworkers of the customer who rely on the product working. |
| Supplier LLM-A | Receives the prompt. Its staff and its training pipeline are outside Fabledesk's control. |

## Impacts on people

| ID | Impact | Who | L | S | Score | Already in place | Still required | Residual now | Linked risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I-01 | Customer personal data in a ticket is sent to Supplier LLM-A and kept or reused there | Customers and other people named in tickets | 4 | 3 | 12 high | Engineers are the only users. The privacy program already limits the ticket store. | Strip personal data before send. Supplier terms on retention and training. | 12 high. Nothing strips the prompt yet. | R-01 |
| I-02 | PHI quoted from an Acme Health ticket is sent to Supplier LLM-A | Acme patients | 3 | 5 | 15 high | The inventory names the problem. The policy blocks the send until terms exist. The block is a rule, not a control in the product. | A real block or redaction before send. Written terms with Acme Health and with Supplier LLM-A. | 15 high. | R-08 |
| I-03 | A confident, wrong fix is applied and a customer loses data or time | Customers, and people who rely on their workspace | 3 | 4 | 12 high | The engineer is required to decide. The assistant cannot change systems itself. | A short review check for Tier 1. A later sample of suggestions for unsupported fixes. | 8 medium, if the engineer actually reviews. 12 high if they do not. | R-03 |
| I-04 | Engineers, especially new ones, stop checking suggestions | Support engineers and, through them, customers | 4 | 3 | 12 high | The policy says a person decides. | Tell engineers the tool can be wrong. Do not use acceptance rate as a performance score. | 9 medium once the guidance is in use. 12 high until then. | R-04 |
| I-05 | A credential pasted into a ticket reaches Supplier LLM-A or comes back in a suggestion | The customer whose secret it is | 2 | 5 | 10 high | Policy forbids sending credentials. | Detection on the prompt, and a rotation step when a real secret was exposed. | 10 high until detection is running. | R-02 |
| I-06 | An engineer asks for clinical advice about a patient named in a ticket, and acts on it | Acme patients | 2 | 5 | 10 high | The inventory and the policy forbid clinical use. | The prompt template refuses that request. The concern route is how an engineer reports that it happened anyway. | 8 medium if the template refuses. 10 high until it does. | R-03, and the out-of-scope rule in the inventory |
| I-08 | Ticket text is crafted to change the assistant's behaviour, and the engineer follows the result | Customers | 2 | 3 | 6 medium | A person still decides. | Guidance that ticket text is untrusted input. | 6 medium. | R-06 |

Likelihood is a judgment for a fictional pre-launch system, not a measured rate. I-07 is under societal impacts.

trust-agent, when the monitoring procedure is written, can flag an email address, a phone number, or a credential pattern in a prompt. It does not read clinical narrative, and it does not know whether a fix is right. I-02 and I-03 are not solved by that batch review.

## Societal impacts

Annex A.5.5 asks for a look at society, in proportion to the system.

TicketScribe is an internal assistant for one company's support desk. It does not allocate benefits, score the public, or decide care. The societal effect that is real and small is the energy used by calls to Supplier LLM-A.

| ID | Impact | L | S | Score | What Fabledesk does |
| --- | --- | --- | --- | --- | --- |
| I-07 | Electricity used by model calls | 5 | 1 | 5 | Noted, not measured, and not a launch condition. Volume is one support desk. Revisit if call volume grows by an order of magnitude. |

No other societal impact is claimed, and none is dismissed by silence. A future use that advises on patient care, or that scores workers, is a new assessment, not a footnote to this one.

## Decision

**Do not launch TicketScribe on 15 December 2026.**

I-01, I-02, and I-05 are high, and the controls that would lower them are not in place. I-02 is the one that would block launch on its own: PHI from an Acme Health ticket has a path to a model supplier, and neither the product nor the contract stops it yet.

The Support Operations Manager accepts this assessment as the picture of the impacts. Acceptance of the assessment is not acceptance of the residual risk. Residual-risk acceptance waits for the treatment plan.

The risk register will carry R-01, R-02, R-03, R-04, R-06, and R-08, plus R-05 (supplier changes the model) and R-07 (the prompt log is kept too long or read too widely), which are risks to the program more than impacts on a person in this table.

## What reopens this assessment

- Any intended use the inventory currently refuses
- Supplier LLM-A changes the model, or the terms on retention and training
- A concern report that describes harm this table missed
- A launch decision, which needs a fresh look at the residual column
