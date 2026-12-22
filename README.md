# ISO/IEC 42001 kit for one AI use case

A readiness kit for **TicketScribe**, an internal assistant at **Fabledesk**, a fictional B2B help-desk company.

One of Fabledesk's customers is **Acme Health**, a fictional telehealth company. Acme staff open support tickets that can quote patient intake details. TicketScribe summarizes a ticket and suggests causes and fix steps. A Fabledesk support engineer decides what to do with the suggestion.

Synthetic data only. This folder is an assessment you can read. It is not a certificate, and it does not claim that Fabledesk or Acme Health conforms to ISO/IEC 42001.

## Readiness decision

**Launch with conditions. Do not launch today.** Ten conditions have to close first, each with an owner, a due date, and the evidence that closes it. Six of the eight risks are high, and nothing stops PHI from reaching the supplier yet.

Read the [one-page decision](docs/00-readiness-decision.md).

## How it works

Each risk is traced from the impact that raised it to the actions, controls, and NIST outcomes that answer it. This picture follows the highest one.

[![TicketScribe readiness dashboard. The launch decision is do not launch. Six of eight risks are high, ten of ten launch conditions are open, and 27 of 36 applicable controls have gaps. Below that, risk R-08, PHI sent to the supplier, is traced from a score of 15 today to a target of 5, through its owner, four actions, six Annex A controls, and three NIST AI RMF subcategories.](docs/images/risk-dashboard.svg)](docs/dashboard.html)

**To use the dashboard,** download or clone this repo and open `docs/dashboard.html` in a browser. Pick any of the eight risks to follow it. It needs no install and no internet connection. GitHub shows the file as code, so it has to be opened from your computer.

The dashboard shows the kit's data. It does not connect to a live system. After a change in `data/`, rebuild the page and the picture with `.venv\Scripts\python tools/build_dashboard.py`.

## The monthly report

After launch, the kit checks what engineers sent to TicketScribe and what came back. It uses [trust-agent](https://github.com/tiffanymwr15/trust-agent), a batch review tool I built, plus a person who reads a sample and decides what each finding means.

**See the [February 2027 sample report](monitoring/monthly-report-2027-02.md).** The log is synthetic. trust-agent found 7 of its 12 planted problems, the manual read found 3, and both missed 2.

To turn any trust-agent report into one you can open and share:

```text
.venv\Scripts\python tools/build_monthly_report.py --report path/to/monthly.json --title "March 2027" --out march-2027
```

It writes a Markdown file and a web page. The [monitoring procedure](docs/13-monitoring-procedure.md) covers the full steps, the limits, and what this check cannot see.

## Where this sits

Three projects, one cast:

| Project | What it shows |
| --- | --- |
| Privacy request pipeline | How Fabledesk handles privacy requests about its own product data |
| CGEP patient-intake capstone | How Acme Health governs the intake API that holds PHI |
| This kit | How Fabledesk governs TicketScribe, including tickets from Acme Health |

This kit does not change the intake API, and it does not implement the privacy request pipeline.

## Status

K0 to K4 are written: inventory, EU AI Act note, AI policy excerpt, AIMS scope, impact assessment, risk register, treatment plan, Statement of Applicability, NIST AI RMF crosswalk, a monitoring procedure rehearsed on a synthetic month, evidence register, internal audit, management review, and readiness decision.

The audit found three real gaps in this kit's own documents. Their corrective actions are open.

Still to come: automatic checks on GitHub, and notes on what a real organization would do differently.

## What is here

- [Readiness decision](docs/00-readiness-decision.md): one page, ten conditions
- [AI system inventory](docs/01-ai-system-inventory.md), and the same record in [data/inventory.yaml](data/inventory.yaml)
- [EU AI Act classification note](docs/02-eu-ai-act-classification.md)
- [AI policy excerpt](docs/03-ai-policy-excerpt.md)
- [AIMS scope](docs/04-aims-scope.md)
- [AI system impact assessment](docs/05-ai-system-impact-assessment.md)
- [Risk register](docs/06-risk-register.md): eight risks, scored on the impact assessment's scale
- [Risk treatment plan](docs/07-risk-treatment-plan.md): 13 actions with owners and dates
- [Statement of Applicability](docs/08-statement-of-applicability.md): all 38 Annex A controls, 36 included and 2 excluded
- [Gap list and NIST AI RMF crosswalk](docs/09-nist-ai-rmf-crosswalk.md)
- [Monitoring procedure](docs/13-monitoring-procedure.md), with the [findings log](monitoring/findings-review-log.csv) and the [synthetic log](data/synthetic/ticketscribe_log_2027-02.json)
- [Evidence register](docs/10-evidence-register.md): what proves each control, and what is still owed
- [Internal audit checklist](docs/11-internal-audit-checklist.md) and [sample report](docs/11b-internal-audit-report-sample.md), with the [corrective-action log](data/corrective_actions.csv)
- [Management review template](docs/12-management-review-template.md) and [sample minutes](docs/12b-management-review-minutes-sample.md)
- [Annex A control catalog](data/annex_a_controls.yaml): all 38 control IDs and short titles

The control titles were checked against a licensed copy of ISO/IEC 42001:2023. The standard's control text is not in this repo. Later documents will paraphrase what each control is asking for.

## Run the checks

```text
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
```

The tests check that the inventory names Fabledesk, Acme Health, and TicketScribe, and that the Annex A catalog has each of the 38 control IDs once. They also check that every control in the Statement of Applicability has a decision and a reason, that every risk and gap has an action and a NIST mapping, and that the documents, the dashboard, and its picture match the CSV files in `data/`. For monitoring, they check that every critical and high finding has a decision and an owner, and that the sample report matches its sources.
