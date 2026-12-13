# EU AI Act classification: TicketScribe

This is an assessment for a fictional company. It is not a legal opinion, and it is not a conclusion that Fabledesk may lawfully deploy TicketScribe.

The system is [AI-001 TicketScribe](01-ai-system-inventory.md). Fabledesk deploys it for its own support engineers. The model is Supplier LLM-A, reached through an API. Acme Health is a customer whose tickets the assistant can read. Acme's patient intake API is a different system, governed in the CGEP capstone.

Regulation (EU) 2024/1689 is in scope for this note because Fabledesk's support work includes tickets about people in the EU. The privacy request pipeline already models that with a `DE` region. Acme Health adds a separate US fact: quoted intake details are PHI. That fact matters for data handling. It does not, by itself, pick the AI Act tier.

## Conclusion

On the intended purpose in the inventory, TicketScribe is **not a high-risk AI system** under Article 6.

The purpose is to summarize a support ticket and suggest technical causes and fix steps to a Fabledesk engineer, who decides. That purpose is outside Annex III. TicketScribe is also not a product, and not a safety component of a product, under the Union harmonisation legislation in Annex I.

PHI in an Acme ticket does not change that. The assistant does not diagnose, triage, decide who receives care, or price health insurance.

## Role

Fabledesk is the deployer of TicketScribe. Supplier LLM-A's provider carries whatever duties attach to that model. This note does not restate those provider duties. It classifies the system Fabledesk puts in front of its engineers.

Acme Health does not deploy TicketScribe. Acme's staff are customers who open tickets.

## Annex III

Article 6(2) lists high-risk systems by area in Annex III. Each area was checked against TicketScribe's intended purpose.

| Annex III area | Why TicketScribe is outside it |
| --- | --- |
| 1. Biometrics | No remote identification, biometric categorisation, or emotion recognition. |
| 2. Critical infrastructure | It is not a safety component in the management of critical digital infrastructure, road traffic, or water, gas, heating, or electricity. |
| 3. Education and vocational training | It does not decide admission, grade learning, or monitor students. |
| 4. Employment, workers' management and access to self-employment | It does not recruit, filter candidates, set terms of work, promote, terminate, allocate tasks from behaviour or traits, or evaluate performance. Engineers are the users. The inventory forbids using it to evaluate them. |
| 5. Essential private and public services | It does not decide eligibility for public benefits, including healthcare benefits. It does not score credit. It does not price life or health insurance. It does not dispatch emergency services. Acme is a telehealth customer, not an insurer, and TicketScribe does not decide whether a patient is seen. |
| 6. Law enforcement | Fabledesk is not a law enforcement authority, and the assistant does not assess offending, evidence, or victims. |
| 7. Migration, asylum and border control | No use by a public authority for those purposes. |
| 8. Administration of justice and democratic processes | It does not apply the law to a set of facts, and it does not influence an election or a vote. |

Point 4 is the closest employment question, because the users are workers. The system does not manage those workers. Point 5 is the closest health question, because a customer is a telehealth company. The system does not grant or refuse care.

## Article 6(1) and medical devices

High-risk also covers an AI system that is itself a product, or a safety component of a product, under the legislation in Annex I. That list includes medical-device rules.

TicketScribe is an internal support tool. It is not placed on the market as a device. It is not a safety component of Acme's intake API. It cannot write to that API. A ticket that quotes a reason for visit is still a support ticket.

## Prohibited practices

Article 5 is a poor fit for this system. TicketScribe does not do social scoring, untargeted scraping for facial recognition, emotion recognition in a workplace, or any of the other banned practices. The inventory's ban on evaluating engineers is there so a later feature cannot drift into workplace emotion or behaviour scoring without a new assessment.

## Transparency

Article 50 requires transparency for some systems, including ones people interact with directly. Fabledesk's engineers are the people in front of TicketScribe, and they are told it is an AI tool. Customers do not chat with it. This paragraph is an assessment of that design. It is not a finding that Article 50 is satisfied.

## What would reopen this note

Review the classification before any of these continue:

- The assistant drafts a reply that reaches a customer without an engineer sending it
- It scores, ranks, or assigns engineers
- It suggests a diagnosis, a triage level, a treatment, or whether someone should receive care
- Its output is written into the Acme Health intake API
- Fabledesk starts training or fine-tuning a model

A reopen can move the tier. It can also leave the tier where it is and still change the impact assessment. Those are separate questions.

## What this note leaves to later documents

Calling TicketScribe "not high-risk" does not clear the data problem.

Tickets can hold ordinary personal data, credentials, and PHI from Acme Health. Sending that text to Supplier LLM-A needs a redaction or a block before send, terms with Acme, and terms with the supplier. Those belong in the impact assessment, the risk register, and the readiness conditions. They are not fixed by this classification.

trust-agent, when the monitoring procedure is written, can flag patterns such as an email address or a credential in a prompt. It does not read clinical narrative. A batch report is not a PHI control.
