# Statement of Applicability: TicketScribe

**Document:** SOA-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Date:** 21 December 2026, updated 22 December 2026  
**Owner:** AI Governance Committee secretary  
**Approved by:** Support Operations Manager, with the [treatment plan](07-risk-treatment-plan.md)  
**Next review:** Before any launch decision, and on 15 March 2027 at the latest

Clause 6.1.3 asks for a statement of which controls are necessary, with reasons for including and excluding them. This one covers all 38 controls in Annex A of ISO/IEC 42001:2023. It uses control IDs and short titles only. The reasons are Fabledesk's own words, not the standard's. It is not a claim of conformity.

The data is in [`data/soa.csv`](../data/soa.csv). Gaps are explained in the [gap list and crosswalk](09-nist-ai-rmf-crosswalk.md).

## Summary

| Status | Controls | Meaning |
| --- | --- | --- |
| Implemented | 9 | The document or practice exists, and the evidence is in this repo. |
| Partial | 14 | Something exists, and something needed is missing. |
| Planned | 13 | Needed, and not started beyond the plan. |
| Not applicable | 2 | Excluded, with a reason. |

27 of the 36 applicable controls have a gap. That is the expected picture for a system in pre-launch review, and it is why the decision is still do not launch.

## The exclusions

Fabledesk is an **AI user** of a supplier's model, as the [scope](04-aims-scope.md) records. That excludes two controls, **A.7.2** and **A.7.3**, which concern data for building a model and acquiring data. Fabledesk does neither.

The same argument does not remove A.6.1.2 or A.6.1.3. Fabledesk writes the prompt template and the filter. That work is small, but it is development, and a mistake in it could send customer data to the supplier. Those controls stay in, sized to that work.

## Controls

Evidence numbers are the document numbers in this folder.

### A.2 Policies related to AI

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.2.2 | AI policy | Yes | Engineers need one written rule for what may go into a prompt. The policy excerpt sets it. | Implemented | AI Governance Committee secretary | [03](03-ai-policy-excerpt.md) | None |
| A.2.3 | Alignment with other organizational policies | Yes | TicketScribe touches privacy, security, and acceptable-use rules that already exist. The excerpt says where they meet. | Implemented | AI Governance Committee secretary | [03](03-ai-policy-excerpt.md) | None |
| A.2.4 | Review of the AI policy | Yes | The tool and its supplier can change. Review is quarterly and on named triggers. The first review is due 15 March 2027. | Implemented | AI Governance Committee secretary | [03](03-ai-policy-excerpt.md) | None |

### A.3 Internal organization

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.3.2 | AI roles and responsibilities | Yes | Four roles share this system. The inventory names the owners, but no chart shows who decides and who is consulted. | Partial | AI Governance Committee secretary | [01](01-ai-system-inventory.md) | G-09 |
| A.3.3 | Reporting of concerns | Yes | Engineers will see problems first. The reporting route is written. The log behind it is not open. | Partial | AI Governance Committee secretary | [03](03-ai-policy-excerpt.md) | G-09 |

### A.4 Resources for AI systems

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.4.2 | Resource documentation | Yes | Fabledesk cannot assess a change it cannot see. The inventory covers the data and the supplier, not the tooling or hosting. | Partial | Platform Engineering Lead | [01](01-ai-system-inventory.md) | G-10 |
| A.4.3 | Data resources | Yes | Ticket text is the source of the largest risks. The inventory records what moves in and out, and which categories can appear. | Implemented | Privacy lead | [01](01-ai-system-inventory.md) | None |
| A.4.4 | Tooling resources | Yes | The prompt template, the filter, and trust-agent are tools this system relies on. They are not recorded yet. | Planned | Platform Engineering Lead | None yet | G-10 |
| A.4.5 | System and computing resources | Yes | The API region and hosting decide where customer data travels. They are not recorded yet. | Planned | Platform Engineering Lead | None yet | G-10 |
| A.4.6 | Human resources | Yes | Human review is the main safeguard, so reviewer skill is a resource. Training does not exist yet. | Planned | Support Operations Manager | None yet | G-07 |

### A.5 Assessing impacts of AI systems

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.5.2 | AI system impact assessment process | Yes | TicketScribe can affect customers and Acme patients. The process and its triggers are written. | Implemented | AI Governance Committee secretary | [05](05-ai-system-impact-assessment.md) | None |
| A.5.3 | Documentation of AI system impact assessments | Yes | The assessment has to outlast the launch decision. It is kept while the system is in scope and for 24 months after. | Implemented | AI Governance Committee secretary | [05](05-ai-system-impact-assessment.md) | None |
| A.5.4 | Assessing AI system impact on individuals or groups of individuals | Yes | Seven impacts on people are scored, including the PHI path. | Implemented | AI Governance Committee secretary | [05](05-ai-system-impact-assessment.md) | None |
| A.5.5 | Assessing societal impacts of AI systems | Yes | Societal impact is small and was still checked. Energy use is noted. | Implemented | AI Governance Committee secretary | [05](05-ai-system-impact-assessment.md) | None |

### A.6.1 Management guidance for AI system development

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.6.1.2 | Objectives for responsible development of AI system | Yes | Included because Fabledesk writes the prompt template and the filter. The policy principles give direction, but no objectives exist for the build. | Partial | AI Governance Committee secretary | [03](03-ai-policy-excerpt.md) | G-11 |
| A.6.1.3 | Processes for responsible AI system design and development | Yes | Included for the same integration work. A template change can undo a safeguard, so it needs a change process. | Planned | AI Governance Committee secretary | None yet | G-11 |

### A.6.2 AI system life cycle

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.6.2.2 | AI system requirements and specification | Yes | Intended and refused uses are written. The filter and template have no testable requirements yet. | Partial | Platform Engineering Lead | [01](01-ai-system-inventory.md) | G-01 |
| A.6.2.3 | Documentation of AI system design and development | Yes | The integration layer is Fabledesk's own design. It is not documented yet. | Planned | Platform Engineering Lead | None yet | G-01 |
| A.6.2.4 | AI system verification and validation | Yes | The filter, the refusals, and the suggestions need a test before launch. None has been run. | Planned | Platform Engineering Lead | None yet | G-04 |
| A.6.2.5 | AI system deployment | Yes | Launch depends on conditions, and the treatment plan lists them. The release steps are not written. | Partial | Support Operations Manager | [07](07-risk-treatment-plan.md) | G-04 |
| A.6.2.6 | AI system operation and monitoring | Yes | Risk continues after launch. The procedure is drafted and rehearsed on a synthetic month. It is not approved, and nothing is live. | Partial | AI Governance Committee secretary | [13](13-monitoring-procedure.md) | G-05 |
| A.6.2.7 | AI system technical documentation | Yes | Engineers, the reviewer, and an auditor each need technical detail. It is not written yet. | Planned | Platform Engineering Lead | None yet | G-10 |
| A.6.2.8 | AI system recording of event logs | Yes | Monitoring needs a log, and the log holds sensitive text. Its fields, retention, and access are written. The log is not built. | Partial | Privacy lead | [13](13-monitoring-procedure.md) | G-06 |

### A.7 Data for AI systems

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.7.2 | Data for development and enhancement of AI system | No | Excluded. Fabledesk does not train, fine-tune, or enhance a model, as the scope statement and the inventory record. Starting that work reopens this row. | Not applicable | Platform Engineering Lead | [04](04-aims-scope.md) | None |
| A.7.3 | Acquisition of data | No | Excluded. Fabledesk acquires no dataset for TicketScribe. The only input is ticket text it already holds, which A.7.4 to A.7.6 cover. Buying or collecting data reopens this row. | Not applicable | Platform Engineering Lead | [04](04-aims-scope.md) | None |
| A.7.4 | Quality of data for AI systems | Yes | A thin or garbled ticket leads to a poor suggestion. No input quality check exists. | Planned | Platform Engineering Lead | None yet | G-04 |
| A.7.5 | Data provenance | Yes | A prompt must trace back to its ticket, or a privacy request cannot reach it. The log design includes the ticket ID. The log is not built. | Partial | Privacy lead | [13](13-monitoring-procedure.md) | G-06 |
| A.7.6 | Data preparation | Yes | Removing personal data before send is data preparation. The rules are written, but no filter applies them. | Partial | Platform Engineering Lead | [03](03-ai-policy-excerpt.md) | G-01 |

### A.8 Information for interested parties of AI systems

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.8.2 | System documentation and information for users | Yes | Engineers need to know what the tool does and where it fails. The guidance is not written. | Planned | Support Operations Manager | None yet | G-07 |
| A.8.3 | External reporting | Yes | A customer harmed by a bad fix needs a way to say so. No route is published. | Planned | Privacy lead | None yet | G-08 |
| A.8.4 | Communication of incidents | Yes | A sent credential or PHI triggers notice to a customer. The steps are not written. | Planned | Privacy lead | None yet | G-08 |
| A.8.5 | Information for interested parties | Yes | Customers have an interest in a new recipient of their ticket text. The duties to tell them are not listed. | Planned | Privacy lead | None yet | G-03 |

### A.9 Use of AI systems

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.9.2 | Processes for responsible use of AI systems | Yes | Use of the tool is where harm happens. The policy sets the rules. Engineers have no checklist or training. | Partial | Support Operations Manager | [03](03-ai-policy-excerpt.md) | G-07 |
| A.9.3 | Objectives for responsible use of AI system | Yes | The policy principles act as objectives for use. The draft monitoring limits make some of them measurable. The committee has not approved those limits. | Partial | AI Governance Committee secretary | [13](13-monitoring-procedure.md) | G-05 |
| A.9.4 | Intended use of the AI system | Yes | Drift from intended use would change the risk and the EU AI Act result. Intended and refused uses are recorded. | Implemented | Support Operations Manager | [01](01-ai-system-inventory.md) | None |

### A.10 Third-party and customer relationships

| Control | Title | Applies | Why | Status | Owner | Evidence | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A.10.2 | Allocating responsibilities | Yes | Fabledesk, Supplier LLM-A, and customers each hold part of the duty. The scope describes the parties, but no agreement divides the work. | Partial | Privacy lead | [04](04-aims-scope.md) | G-02 |
| A.10.3 | Suppliers | Yes | The model is bought, not built. The policy limits TicketScribe to one approved supplier, but its terms are not agreed. | Partial | Privacy lead | [03](03-ai-policy-excerpt.md) | G-02 |
| A.10.4 | Customers | Yes | Customers never see TicketScribe, but their ticket text goes through it. Acme Health tickets can hold PHI. No customer terms cover this yet. | Planned | Privacy lead | None yet | G-03 |
