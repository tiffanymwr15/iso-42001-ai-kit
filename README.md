# ISO/IEC 42001 kit for one AI use case

A readiness kit for **TicketScribe**, an internal assistant at **Fabledesk**, a fictional B2B help-desk company.

One of Fabledesk's customers is **Acme Health**, a fictional telehealth company. Acme staff open support tickets that can quote patient intake details. TicketScribe summarizes a ticket and suggests causes and fix steps. A Fabledesk support engineer decides what to do with the suggestion.

Synthetic data only. This folder is an assessment you can read. It is not a certificate, and it does not claim that Fabledesk or Acme Health conforms to ISO/IEC 42001.

## Where this sits

Three projects, one cast:

| Project | What it shows |
| --- | --- |
| Privacy request pipeline | How Fabledesk handles privacy requests about its own product data |
| CGEP patient-intake capstone | How Acme Health governs the intake API that holds PHI |
| This kit | How Fabledesk governs TicketScribe, including tickets from Acme Health |

This kit does not change the intake API, and it does not implement the privacy request pipeline.

## Status

K0 and K1 are written: inventory, EU AI Act note, AI policy excerpt, AIMS scope, and impact assessment.

Still to come: the readiness decision, risk register, Statement of Applicability, NIST AI RMF crosswalk, monitoring procedure, evidence register, internal audit, and management review.

## What is here

- [AI system inventory](docs/01-ai-system-inventory.md), and the same record in [data/inventory.yaml](data/inventory.yaml)
- [EU AI Act classification note](docs/02-eu-ai-act-classification.md)
- [AI policy excerpt](docs/03-ai-policy-excerpt.md)
- [AIMS scope](docs/04-aims-scope.md)
- [AI system impact assessment](docs/05-ai-system-impact-assessment.md)
- [Annex A control catalog](data/annex_a_controls.yaml): all 38 control IDs and short titles

The control titles were checked against a licensed copy of ISO/IEC 42001:2023. The standard's control text is not in this repo. Later documents will paraphrase what each control is asking for.

## Run the checks

```text
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
```

The tests check that the inventory names Fabledesk, Acme Health, and TicketScribe, and that the Annex A catalog has each of the 38 control IDs once.
