# AI system inventory: TicketScribe

Fabledesk is a fictional B2B help-desk company. Acme Health is a fictional telehealth company, and a Fabledesk customer. Every person in this kit is invented. Email addresses, when they appear later, use `fabledesk.example`.

The machine-readable copy is [`data/inventory.yaml`](../data/inventory.yaml).

This entry is the inventory record for one system. It supports the kind of inventory an AI management system keeps under ISO/IEC 42001 clause 4, and it is the record a NIST AI RMF GOVERN 1.6 mechanism would point to. It does not quote the standard.

## The organizations

**Fabledesk** sells a help-desk product. The privacy request pipeline already describes four of its stores: an account directory, product analytics, support tickets, and a marketing list. Ticket retention in that inventory is a company rule: keep a ticket until the request is done, then 24 months after close. TicketScribe does not replace that store. It reads ticket text in order to draft a summary and a suggestion.

**Acme Health** is a 50-person telehealth company. Patients submit intake forms before a first visit, and that submission is PHI. The CGEP capstone governs Acme's patient intake API. This kit does not change that API, and TicketScribe is not part of it.

Acme staff open Fabledesk tickets when they need help with the product. A ticket can quote intake context: a patient id, a reason for visit, a complaint. That quoted text is PHI in Fabledesk's ticket store. That is the reason this assistant is harder to launch than a generic ticket bot.

Fabledesk already names four processors in the privacy inventory: Parchment Mail, Lantern Metrics, Quill Archive, and Cedar Ads. **Supplier LLM-A** is a fifth party, and only for TicketScribe. Quill Archive stores tickets. Supplier LLM-A receives whatever ticket text the assistant sends.

## The system

| Field | Value |
| --- | --- |
| System ID | AI-001 |
| Name | TicketScribe |
| Organization | Fabledesk |
| Customer in scope for this review | Acme Health |
| Lifecycle stage | Pre-launch readiness review |
| Purpose | Summarize a support ticket. Suggest likely causes and fix steps. |
| Intended users | Fabledesk Tier 1 and Tier 2 support engineers |
| Business owner | Support Operations Manager |
| Technical owner | Platform Engineering Lead |
| AI governance contact | AI Governance Committee secretary |
| Model | Third-party hosted LLM, called through an API |
| Supplier | Supplier LLM-A |
| Human oversight | The engineer reviews the suggestion and decides whether to use it |

## Intended use

An engineer opens a Fabledesk ticket, including a ticket from Acme Health. TicketScribe returns three things: a summary, suggested causes, and suggested fix steps. The engineer writes any reply and takes any action. The assistant does not send the reply.

## Out of scope

These uses are refused, not merely discouraged:

- Replies that go to a customer without an engineer sending them
- Automatic changes to Fabledesk systems
- Automatic changes to the Acme Health intake API
- Evaluation of engineer performance, ranking, or task assignment based on behaviour
- Clinical suggestions: diagnosis, triage, treatment advice, or a view on whether someone should receive care

If any of those uses starts, the EU AI Act note and this inventory are reviewed again before the use continues.

## Data

| Direction | What moves |
| --- | --- |
| In | Ticket subject and body, product and version, error logs a user attaches, the engineer's prompt. An Acme ticket may include a patient id and intake details. |
| Out | Summary, suggested causes, suggested fix steps |

Categories that can appear in that text:

- Customer identifiers and contact details
- Support content
- Credentials a person pasted into a ticket
- PHI, when an Acme Health ticket quotes intake details

The prompt and output log is a separate record from the ticket store. What it keeps, who can read it, and how long it lasts will be set in the monitoring procedure. It is not set in this entry.

## Who is affected

- Fabledesk support engineers, who rely on the suggestion
- Fabledesk customers other than Acme, whose personal data can sit in a ticket
- Acme Health, as the customer who may have pasted PHI
- Acme's patients, when a ticket quotes them
- Supplier LLM-A, as the party that receives the prompt
- Fabledesk's privacy lead, because the same ticket store is in the privacy request pipeline

## What is not true yet

Redaction before send, supplier terms for Supplier LLM-A, and the monthly review are launch conditions. They are not implemented in this slice. The lifecycle stage stays "pre-launch readiness review" until those conditions are written down with owners.
