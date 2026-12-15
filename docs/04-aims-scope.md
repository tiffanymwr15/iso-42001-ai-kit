# Scope of the AI management system

**Document:** AIMS-SCOPE-001  
**Organization:** Fabledesk (fictional)  
**Date:** 15 December 2026  
**Owner:** AI Governance Committee secretary  
**Next review:** 15 March 2027, with the [AI policy excerpt](03-ai-policy-excerpt.md)

This is the scope statement for Fabledesk's AI management system. Clause 4.3 asks for the boundaries and for the statement to be documented. The statement considers the context in clause 4.1 and the interested parties in clause 4.2. It does not quote the standard.

The system inside this scope today is [AI-001 TicketScribe](01-ai-system-inventory.md).

## What Fabledesk is, for this system

Fabledesk sells a help-desk product. For TicketScribe, Fabledesk is an **AI user**. It deploys a third-party model, Supplier LLM-A, and adds a thin integration layer: the prompt template, and later a retrieval step over internal runbooks if that step is built. Fabledesk does not train or fine-tune a model, and it does not offer TicketScribe as a product.

That role is why later control decisions can exclude model-development work, and why they cannot exclude supplier oversight, use, monitoring, or the handling of customer data.

Acme Health is a customer. Acme is not the organization that owns this management system. Acme's patient intake API stays in the CGEP capstone.

## External and internal issues

Clause 4.1 asks what outside and inside the company affects whether this management system can do its job. Fabledesk records these.

**Outside**

- Customers in the EU are already in the privacy pipeline, including a `DE` region. Ticket text about those customers can be personal data. The [EU AI Act note](02-eu-ai-act-classification.md) treats TicketScribe as not high-risk on its intended purpose. That note is an assessment, not a legal conclusion.
- Acme Health staff can quote intake details into tickets. That quoted text is PHI. Sending it to Supplier LLM-A is the sharp edge of this scope.
- Supplier LLM-A can change the model, keep prompts, or use them for training. Fabledesk depends on that supplier and does not control the model.
- Climate change was checked as an issue. For this system it shows up as the energy used by model calls. The impact assessment notes that and does not measure it. It does not add organizations, systems, or sites to the scope.

**Inside**

- Support engineers in Tier 1 and Tier 2 are the users. A person still decides.
- The privacy program already inventories the ticket store, sets a 24-month retention after close, and names four processors. Supplier LLM-A is a fifth party, and only for prompts.
- TicketScribe is in a pre-launch review. Redaction before send, supplier terms, and monthly monitoring are not built yet.
- Fabledesk's objectives for this system are the principles in the policy excerpt: a person decides, prompts stay small, engineers know it is AI, the supplier is known, and the tool stays out of clinical and employment decisions.

## Interested parties

Clause 4.2 asks who cares, what they need, and which of those needs this management system will take on.

| Interested party | What they need | Taken on by this management system |
| --- | --- | --- |
| Support engineers | To know the tool is AI, to keep a say in the reply, and to have a place to report a concern | Yes. Policy excerpt and the concern route. |
| Fabledesk customers, including Acme Health | Ticket text is not sent onward without a rule, and a suggested fix is not applied on its own | Yes, for TicketScribe's handling of ticket text. |
| People described in tickets, including Acme patients | Personal data and PHI are not reused for a new purpose by surprise | Yes, as a data-handling condition on prompts. Clinical care stays with Acme. |
| Privacy lead | The ticket store's existing purposes, retention, and request handling still hold | Yes, by alignment. This system does not operate the request pipeline. |
| AI Governance Committee | A documented system, a review cadence, and a record of decisions | Yes. |
| Supplier LLM-A | A defined use and terms for the prompts it receives | Yes, as supplier oversight. The supplier's own model governance is out of scope. |
| Quill Archive and the other existing processors | Clarity that TicketScribe does not replace them | Yes, as a boundary. Their contracts are not rewritten here. |
| Regulators | Applicable requirements are considered | Assessed in the EU AI Act note and the impact assessment. This scope is not a filing and not a legal opinion. |

## In scope

- The decision to let Fabledesk support engineers use TicketScribe
- The prompt path from a Fabledesk ticket to Supplier LLM-A, and the summary and suggestions that come back
- Prompt templates, and retrieval over internal runbooks if that retrieval is added
- Rules for personal data, credentials, and PHI in prompts
- Impact assessment, risk treatment, and the statement of applicability for this system
- Supplier review for Supplier LLM-A
- The planned monthly review of the prompt and output log
- Concern reports about this system

## Out of scope

| Excluded | Why |
| --- | --- |
| Acme Health's intake API, and the safeguards around it | That is Acme's system. The CGEP capstone covers it. TicketScribe cannot write to it. |
| The privacy request pipeline as a workflow | It is a separate system. This management system uses its inventory and retention rules and does not replace them. |
| Training or fine-tuning a model | Fabledesk does not do that work. If it starts, the scope is revised before the work continues. |
| Any AI tool other than TicketScribe | Nothing else is in the inventory. A new tool is added to the inventory and the scope before use. |
| Customer-facing replies, automatic changes, engineer evaluation, and clinical suggestions | The inventory refuses these uses. They are foreseeable misuse, handled in the impact assessment, and they are not an allowed activity. |
| Parchment Mail, Lantern Metrics, Quill Archive, and Cedar Ads, except where a prompt creates a new disclosure | They already have a place in the privacy inventory. |

## Where the scope lives

This file is the documented scope. The committee reviews it on the same day as the policy excerpt. A change to TicketScribe's role, from user of a supplier model to developer of its own model, reopens this statement before the change.
