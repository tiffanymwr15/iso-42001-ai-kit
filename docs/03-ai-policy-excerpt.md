# AI policy excerpt

**Document:** POL-AI-001, excerpt  
**Organization:** Fabledesk (fictional)  
**Date:** 15 December 2026  
**Owner:** AI Governance Committee secretary  
**Approved by:** AI Governance Committee, for this readiness review  
**Next review:** 15 March 2027, or sooner if TicketScribe's intended use changes

This is an excerpt, not the whole policy manual. It is the part that governs TicketScribe and any later internal AI tool Fabledesk adds to the [system inventory](01-ai-system-inventory.md). It is not legal advice, and it is not a claim that Fabledesk conforms to ISO/IEC 42001.

It stands in for the AI policy asked for by clause 5.2 and by Annex A controls A.2.2, A.2.3, and A.2.4. The words below are Fabledesk's. They are not a quotation of the standard.

## Purpose

Fabledesk uses AI only where a person remains accountable for the outcome. TicketScribe may help a support engineer understand a ticket. It may not act for that engineer.

The policy gives the committee a frame for later objectives: keep the assistant inside its intended use, keep customer data from leaving Fabledesk without a reason, and review the tool on a set cadence.

## Principles

1. **A person decides.** An engineer reads the suggestion and chooses what to do. TicketScribe does not send replies, change systems, or close tickets.
2. **Use the least data that will do the job.** Prompts carry the ticket text the engineer needs, not a dump of the account, the marketing list, or the analytics stream.
3. **Say that it is AI.** Support engineers are told they are using an AI tool. Customers are not put in front of it.
4. **Know the supplier.** Supplier LLM-A is an approved supplier for this one system. A new model supplier needs a committee decision before any ticket text is sent.
5. **Stay out of clinical and employment decisions.** TicketScribe does not diagnose, triage, or advise on treatment. It does not rank engineers or decide their work.

## Rules for ticket text

These rules apply before a prompt is sent to Supplier LLM-A.

- Approved tool only. TicketScribe is the only assistant allowed to read Fabledesk ticket text. Pasting a ticket into a personal chatbot is out of policy.
- No credentials. A password, key, token, or connection string in a ticket is removed before send. If it cannot be removed, the ticket is not sent.
- Personal data stays small. Names, emails, and phone numbers are removed when the engineer can still get a useful summary without them.
- Acme Health tickets are a special case. If the ticket quotes a patient id, a reason for visit, or any other intake detail, that text is PHI. It is blocked until it is removed, or until Fabledesk has written terms with Acme Health and with Supplier LLM-A that cover that data. Those terms are not in place on this date. See the [impact assessment](05-ai-system-impact-assessment.md).
- The engineer does not paste the suggestion to the customer as if it were their own unchecked note.

The privacy request pipeline still governs the ticket store. This policy does not change retention, discovery, or deletion. Quill Archive still stores tickets. Supplier LLM-A is an additional recipient, and only of the prompt TicketScribe actually sends.

## How this lines up with other policies

Annex A.2.3 asks the organization to see where its other policies meet its AI objectives. For Fabledesk, three already do.

| Existing policy | What TicketScribe must respect |
| --- | --- |
| Privacy program | Ticket categories, purposes, and the 24-month retention after close stay as written in the privacy inventory. A person can still make a privacy request about the ticket store. Prompts are a new disclosure and need their own retention rule, which the monitoring procedure will set. |
| Information security | Credentials in tickets are an incident, not a prompt. Access to the prompt and output log is limited to the reviewer named in the monitoring procedure. |
| Acceptable use | Engineers use TicketScribe for support work only. They do not use it to evaluate a colleague, draft a customer reply that sends itself, or ask for clinical advice. |

Customer contracts sit beside these. Acme Health's intake API is Acme's system. This policy covers only what Fabledesk does with ticket text.

## Review

The secretary reviews this excerpt every quarter, and also when any of these happen:

- TicketScribe's intended use changes
- A new AI system is added to the inventory
- Supplier LLM-A changes the model, the retention terms, or whether prompts are used for training
- A concern report, an audit finding, or an impact-assessment reopen says the excerpt is no longer fit

The review checks three things: the excerpt still matches how engineers work, it still matches the privacy and security policies, and the objectives for the year still fit under it. The committee records the result. A review with no change is still a review.

## Reporting a concern

Anyone at Fabledesk can report a concern about TicketScribe to the AI Governance Committee secretary. That includes a wrong suggestion that was sent to a customer, a prompt that contained PHI or a credential, and pressure to use the assistant for something the inventory forbids.

The secretary logs the report, names an owner, and brings open items to the committee. The log itself is a later build. The route is this paragraph. Retaliation for a good-faith report is out of policy.

This route is the process described by Annex A.3.3. It is separate from a privacy request, which still goes to the privacy lead.
