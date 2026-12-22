# Gap list and NIST AI RMF crosswalk: TicketScribe

**Document:** GAP-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Date:** 21 December 2026, updated 22 December 2026  
**Owner:** AI Governance Committee secretary  

This lists every gap in the [Statement of Applicability](08-statement-of-applicability.md) and maps each gap and each [risk](06-risk-register.md) to the NIST AI Risk Management Framework 1.0. The data is in [`data/crosswalk.csv`](../data/crosswalk.csv).

The mapping is Fabledesk's judgment. It is not an official crosswalk from NIST or ISO, and closing a gap does not show that a NIST outcome is met.

## Gaps

The 27 controls with a gap group into 11 pieces of work. Each control appears once. Action IDs, owners, and dates are in the [treatment plan](07-risk-treatment-plan.md).

| Gap | What is missing | Annex A controls | Closed by | NIST AI RMF |
| --- | --- | --- | --- | --- |
| G-01 | **Nothing in the product enforces the data rules or refused uses.** The policy forbids the send. No built control stops it. | A.6.2.2, A.6.2.3, A.7.6 | T-01, T-02, T-06 | MAP 1.6, MEASURE 2.10, MANAGE 1.3 |
| G-02 | **No written terms with Supplier LLM-A.** Fabledesk depends on a supplier whose retention and training terms are not agreed. | A.10.2, A.10.3 | T-03 | GOVERN 6.1, MANAGE 3.1 |
| G-03 | **Customers have not been told, and Acme Health has not agreed.** Customer contracts and PHI obligations come before the send. | A.8.5, A.10.4 | T-04, T-05 | GOVERN 1.1, MAP 5.2 |
| G-04 | **TicketScribe has not been tested.** A launch decision needs test results to stand on. | A.6.2.4, A.6.2.5, A.7.4 | T-08 | MEASURE 2.3, MEASURE 2.5, MANAGE 1.1 |
| G-05 | **The monitoring procedure is not approved.** It is drafted and rehearsed, with limits and a named reviewer. The committee has not approved it. | A.6.2.6, A.9.3 | T-10 | GOVERN 1.5, MEASURE 2.4, MANAGE 4.1 |
| G-06 | **The log is designed but not built.** The log is needed for accountability, and it is a privacy risk in itself. | A.6.2.8, A.7.5 | T-09 | MEASURE 2.8, MEASURE 2.10 |
| G-07 | **Engineers have no guidance or training.** Human review is the main safeguard, so the reviewers have to be prepared. | A.4.6, A.8.2, A.9.2 | T-07 | GOVERN 2.2, GOVERN 3.2, MAP 3.4 |
| G-08 | **No incident steps and no route for customers to report harm.** A sent credential or PHI needs a rehearsed response. | A.8.3, A.8.4 | T-11 | GOVERN 4.3, MEASURE 3.3, MANAGE 4.3 |
| G-09 | **Roles are named, but not set out in one place.** Owners exist in the inventory. There is no responsibility chart, and the concern log is not open. | A.3.2, A.3.3 | T-13 | GOVERN 2.1, MEASURE 3.3 |
| G-10 | **Resources and technical detail are not recorded.** Model version, API region, tooling, and hosting are unknown to a reader. | A.4.2, A.4.4, A.4.5, A.6.2.7 | T-12 | MAP 2.1, MAP 4.1, MAP 4.2 |
| G-11 | **Integration work has no objectives or change process.** The prompt template and filter are small, but they are still development. | A.6.1.2, A.6.1.3 | T-13 | GOVERN 1.2, MAP 1.6 |

**Start with G-01.** It covers the filter and the Acme Health exclusion, which treat three of the six high risks: R-01, R-02, and R-08.

## Risks

The category is the matching risk in NIST AI 600-1, the Generative AI Profile.

| Risk | Title | NIST AI 600-1 category | NIST AI RMF | Why |
| --- | --- | --- | --- | --- |
| R-01 | Personal data sent to the supplier | Data Privacy | MEASURE 2.10, MANAGE 1.3 | Privacy risk is examined, and a high risk gets a planned response. |
| R-02 | Credentials exposed | Information Security | MEASURE 2.7, MANAGE 4.3 | A security risk with an incident path. |
| R-03 | Wrong fix applied | Confabulation | MAP 2.2, MEASURE 2.5 | The limits of the model are documented, and its validity is tested. |
| R-04 | Engineers stop checking | Human-AI Configuration | GOVERN 3.2, MAP 3.5 | Human oversight is defined, with roles that match. |
| R-05 | Supplier changes the model | Value Chain and Component Integration | GOVERN 6.2, MANAGE 3.2 | A third-party model is monitored, with a plan for when it fails. |
| R-06 | Prompt injection | Information Security | MEASURE 2.7 | Security and resilience are evaluated. |
| R-07 | Prompt log overexposed | Data Privacy | GOVERN 1.5, MEASURE 2.10 | Review roles are defined, and the privacy risk of the log is examined. |
| R-08 | PHI sent to the supplier | Data Privacy | GOVERN 1.1, MEASURE 2.10, MANAGE 1.3 | Legal duties on PHI, privacy risk, and a response to a high risk. |

## The NIST subcategories used

These are paraphrases, checked on 21 December 2026 against the [AI RMF 1.0 Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) on the NIST site. The generative AI categories come from [NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf).

| Subcategory | What it covers | Used by |
| --- | --- | --- |
| GOVERN 1.1 | Legal and regulatory requirements are understood and managed | G-03, R-08 |
| GOVERN 1.2 | Trustworthy AI characteristics are built into policies and practices | G-11 |
| GOVERN 1.5 | Monitoring and periodic review are planned, with roles and frequency | G-05, R-07 |
| GOVERN 2.1 | Roles, responsibilities, and lines of communication are documented | G-09 |
| GOVERN 2.2 | Staff and partners get AI risk training for their duties | G-07 |
| GOVERN 3.2 | Roles for human oversight of AI are defined | G-07, R-04 |
| GOVERN 4.3 | Practices support testing, incident identification, and information sharing | G-08 |
| GOVERN 6.1 | Policies address third-party AI risks | G-02 |
| GOVERN 6.2 | Contingency processes cover failures in high-risk third-party data or AI | R-05 |
| MAP 1.6 | System requirements are gathered and understood, including privacy | G-01, G-11 |
| MAP 2.1 | The tasks and methods the system uses are defined | G-10 |
| MAP 2.2 | Knowledge limits and human oversight of output are documented | R-03 |
| MAP 3.4 | Operator proficiency processes are defined and assessed | G-07 |
| MAP 3.5 | Human oversight processes are defined and documented | R-04 |
| MAP 4.1 | Technology and legal risks of components, including third-party, are mapped | G-10 |
| MAP 4.2 | Internal controls for components, including third-party, are documented | G-10 |
| MAP 5.2 | Regular engagement with affected parties is in place | G-03 |
| MEASURE 2.3 | Performance is measured in conditions like the deployment setting | G-04 |
| MEASURE 2.4 | The system and its components are monitored in production | G-05 |
| MEASURE 2.5 | The system is shown to be valid and reliable, with limits documented | G-04, R-03 |
| MEASURE 2.7 | Security and resilience are evaluated | R-02, R-06 |
| MEASURE 2.8 | Transparency and accountability risks are examined | G-06 |
| MEASURE 2.10 | Privacy risk is examined and documented | G-01, G-06, R-01, R-07, R-08 |
| MEASURE 3.3 | Users and affected people can report problems and appeal outcomes | G-08, G-09 |
| MANAGE 1.1 | A decision is made on whether the system should proceed | G-04 |
| MANAGE 1.3 | Responses to high-priority risks are planned and documented | G-01, R-01, R-08 |
| MANAGE 3.1 | Third-party risks are monitored, with controls applied | G-02 |
| MANAGE 3.2 | Pre-trained models are monitored as part of maintenance | R-05 |
| MANAGE 4.1 | Post-deployment monitoring plans are implemented | G-05 |
| MANAGE 4.3 | Incidents and errors are communicated, tracked, and responded to | G-08, R-02 |
