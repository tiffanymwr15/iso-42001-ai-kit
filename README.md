# ISO/IEC 42001 kit for one AI use case

A readiness kit for **TicketScribe**, an internal assistant at **Fabledesk**, a fictional B2B help-desk company.

One of Fabledesk's customers is **Acme Health**, a fictional telehealth company. Acme staff open support tickets that can quote patient intake details. TicketScribe summarizes a ticket and suggests causes and fix steps. A Fabledesk support engineer decides what to do with the suggestion.

Synthetic data only. This folder is an assessment you can read. It is not a certificate, and it does not claim that Fabledesk or Acme Health conforms to ISO/IEC 42001.

## How it works

Each risk is traced from the impact that raised it to the actions, controls, and NIST outcomes that answer it. This picture follows the highest one.

[![TicketScribe readiness dashboard. The launch decision is do not launch. Six of eight risks are high, ten of ten launch conditions are open, and 27 of 36 applicable controls have gaps. Below that, risk R-08, PHI sent to the supplier, is traced from a score of 15 today to a target of 5, through its owner, four actions, six Annex A controls, and three NIST AI RMF subcategories.](docs/images/risk-dashboard.svg)](docs/dashboard.html)

**To use the dashboard,** download or clone this repo and open `docs/dashboard.html` in a browser. Pick any of the eight risks to follow it. It needs no install and no internet connection. GitHub shows the file as code, so it has to be opened from your computer.

The dashboard shows the kit's data. It does not connect to a live system. After a change in `data/`, rebuild the page and the picture with `.venv\Scripts\python tools/build_dashboard.py`.

## Where this sits

Three projects, one cast:

| Project | What it shows |
| --- | --- |
| Privacy request pipeline | How Fabledesk handles privacy requests about its own product data |
| CGEP patient-intake capstone | How Acme Health governs the intake API that holds PHI |
| This kit | How Fabledesk governs TicketScribe, including tickets from Acme Health |

This kit does not change the intake API, and it does not implement the privacy request pipeline.

## Status

K0, K1, and K2 are written: inventory, EU AI Act note, AI policy excerpt, AIMS scope, impact assessment, risk register, treatment plan, Statement of Applicability, and NIST AI RMF crosswalk.

TicketScribe is **not approved for launch**. Six of its eight risks are high, and ten actions have to close first.

Still to come: the readiness decision, monitoring procedure, evidence register, internal audit, and management review.

## What is here

- [AI system inventory](docs/01-ai-system-inventory.md), and the same record in [data/inventory.yaml](data/inventory.yaml)
- [EU AI Act classification note](docs/02-eu-ai-act-classification.md)
- [AI policy excerpt](docs/03-ai-policy-excerpt.md)
- [AIMS scope](docs/04-aims-scope.md)
- [AI system impact assessment](docs/05-ai-system-impact-assessment.md)
- [Risk register](docs/06-risk-register.md): eight risks, scored on the impact assessment's scale
- [Risk treatment plan](docs/07-risk-treatment-plan.md): 13 actions with owners and dates
- [Statement of Applicability](docs/08-statement-of-applicability.md): all 38 Annex A controls, 36 included and 2 excluded
- [Gap list and NIST AI RMF crosswalk](docs/09-nist-ai-rmf-crosswalk.md)
- [Annex A control catalog](data/annex_a_controls.yaml): all 38 control IDs and short titles

The control titles were checked against a licensed copy of ISO/IEC 42001:2023. The standard's control text is not in this repo. Later documents will paraphrase what each control is asking for.

## Run the checks

```text
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
```

The tests check that the inventory names Fabledesk, Acme Health, and TicketScribe, and that the Annex A catalog has each of the 38 control IDs once. They also check that every control in the Statement of Applicability has a decision and a reason, that every risk and gap has an action and a NIST mapping, and that the documents, the dashboard, and its picture match the CSV files in `data/`.
