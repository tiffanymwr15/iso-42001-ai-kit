# ISO/IEC 42001 readiness kit for one AI use case

**Should this AI assistant launch?** This kit answers that for one system, from first intake to monthly monitoring, using ISO/IEC 42001:2023 and the NIST AI RMF.

The system is **TicketScribe**, an internal assistant at **Fabledesk**, a fictional help-desk company. It summarizes a support ticket and suggests fixes, and an engineer decides what to do. One customer, **Acme Health**, is a fictional telehealth company whose tickets can quote patient details. That makes the decision hard.

Everything here is synthetic. It is an assessment, not a certificate, and it does not claim that anyone conforms to ISO/IEC 42001.

## Watch the one-minute demo

![Demo with captions. It shows the launch decision, follows two risks through the dashboard, opens the monthly report, and runs the link checker.](docs/images/demo.gif)

It has captions and no sound. The pages and results are real. The mouse pointer, dropdown list, and terminal window are drawn for readability. To share it, download the sharper [MP4 version](docs/demo/ticketscribe-demo.mp4).

## Readiness decision

**Launch with conditions. Do not launch today.** Six of the eight risks are high, and nothing in the product stops patient details from reaching the model supplier yet. All ten conditions have to close first.

| ID | Condition | Risk | Owner | Due |
| --- | --- | --- | --- | --- |
| T-01 | Filter personal data and credentials before send | R-01, R-02 | Platform Engineering Lead | 2027-01-22 |
| T-02 | Keep every Acme Health ticket out, so PHI is not sent | R-08 | Platform Engineering Lead | 2027-01-15 |
| T-03 | Agree written terms with Supplier LLM-A | R-01, R-05, R-08 | Privacy lead | 2027-01-29 |
| T-04 | Tell customers, and record what their contracts require | R-01 | Privacy lead | 2027-01-29 |
| T-06 | Write a prompt template that refuses clinical requests and labels AI output | R-03, R-06 | Platform Engineering Lead | 2027-01-22 |
| T-07 | Train engineers to review every suggestion before using it | R-03, R-04, R-06 | Support Operations Manager | 2027-01-29 |
| T-08 | Test on synthetic tickets against agreed pass marks | R-01, R-02, R-03, R-05, R-06 | Platform Engineering Lead | 2027-01-29 |
| T-09 | Set log contents, retention, and access | R-07 | Privacy lead | 2027-01-22 |
| T-10 | Approve the monitoring procedure | R-01, R-02, R-04, R-07 | AI Governance Committee secretary | 2027-01-29 |
| T-11 | Write and rehearse the incident steps | R-02, R-08 | Privacy lead | 2027-01-29 |

The [one-page decision](docs/00-readiness-decision.md) adds the evidence that closes each one.

## The thread

```mermaid
flowchart TD
    A[Inventory] --> B[EU AI Act note]
    B --> C[Impact assessment]
    C --> D[Risks and treatment]
    D --> E[Statement of Applicability]
    E --> F{{Launch decision}}
    F --> G[Monthly monitoring]
    G --> H[Internal audit]
    H --> I[Management review]
    I -->|changes the plan| D
```

The monitoring, audit, and review steps were rehearsed before launch, on a synthetic month.

## See it: the dashboard

[![TicketScribe readiness dashboard. The launch decision is do not launch. Six of eight risks are high, ten of ten launch conditions are open, and 27 of 36 applicable controls have gaps. Below that, risk R-08, PHI sent to the supplier, is traced from a score of 15 today to a target of 5, through its owner, four actions, six Annex A controls, and three NIST AI RMF subcategories.](docs/images/risk-dashboard.svg)](docs/dashboard.html)

This picture follows the highest risk. **To follow any of the eight,** download or clone this repo and open `docs/dashboard.html` in a browser. It needs no install and no internet connection. GitHub shows the file as code, so it has to be opened from your computer.

## Gaps, mapped to both frameworks

27 of the 36 applicable controls have a gap. They group into 11 pieces of work. The last column is the evidence still owed, by its ID in the [evidence register](docs/10-evidence-register.md).

| Gap | What is missing | ISO/IEC 42001 Annex A | NIST AI RMF | Evidence owed |
| --- | --- | --- | --- | --- |
| G-01 | Nothing in the product enforces the data rules or refused uses | A.6.2.2, A.6.2.3, A.7.6 | MAP 1.6, MEASURE 2.10, MANAGE 1.3 | EV-19, EV-20, EV-24 |
| G-02 | No written terms with Supplier LLM-A | A.10.2, A.10.3 | GOVERN 6.1, MANAGE 3.1 | EV-21 |
| G-03 | Customers have not been told, and Acme Health has not agreed | A.8.5, A.10.4 | GOVERN 1.1, MAP 5.2 | EV-22, EV-23 |
| G-04 | TicketScribe has not been tested | A.6.2.4, A.6.2.5, A.7.4 | MEASURE 2.3, MEASURE 2.5, MANAGE 1.1 | EV-26 |
| G-05 | The monitoring procedure is not approved | A.6.2.6, A.9.3 | GOVERN 1.5, MEASURE 2.4, MANAGE 4.1 | EV-28 |
| G-06 | The log is designed but not built | A.6.2.8, A.7.5 | MEASURE 2.8, MEASURE 2.10 | EV-27 |
| G-07 | Engineers have no guidance or training | A.4.6, A.8.2, A.9.2 | GOVERN 2.2, GOVERN 3.2, MAP 3.4 | EV-25 |
| G-08 | No incident steps and no route for customers to report harm | A.8.3, A.8.4 | GOVERN 4.3, MEASURE 3.3, MANAGE 4.3 | EV-29 |
| G-09 | Roles are named, but not set out in one place | A.3.2, A.3.3 | GOVERN 2.1, MEASURE 3.3 | EV-31 |
| G-10 | Resources and technical detail are not recorded | A.4.2, A.4.4, A.4.5, A.6.2.7 | MAP 2.1, MAP 4.1, MAP 4.2 | EV-30 |
| G-11 | Integration work has no objectives or change process | A.6.1.2, A.6.1.3 | GOVERN 1.2, MAP 1.6 | EV-31 |

The mapping is my judgment, not an official crosswalk. The [full version](docs/09-nist-ai-rmf-crosswalk.md) gives the reasons and maps the risks too.

## Monitoring, with a tool I built

[trust-agent](https://github.com/tiffanymwr15/trust-agent) reviews a file of prompts and outputs in one batch. A person then reads a sample and decides what each finding means. The rehearsal on 100 synthetic events broke three of five limits:

| What is measured | Limit | Result | Outcome |
| --- | --- | --- | --- |
| Prompts with a confirmed credential | 0 | 2 | Outside limit |
| Prompts with confirmed PHI | 0 | 1 | Outside limit |
| Prompts with confirmed personal data | 2% or less | 5% | Outside limit |
| Use outside business hours | 10% or less | 9% | Within limit |
| Review checklist completed | 95% or more | 96% | Within limit |

**It does not catch everything.** Of 12 planted problems, trust-agent found 7, the manual read found 3, and both missed 2. See the [sample report](monitoring/monthly-report-2027-02.md), the [findings log](monitoring/findings-review-log.csv), and the [procedure](docs/13-monitoring-procedure.md).

## The audit found real gaps in this kit

The [sample audit](docs/11b-internal-audit-report-sample.md) checked these documents and found three nonconformities. They are not staged. They stay open, with owners and due dates, so you can follow the trail.

## Run it yourself

You need Python 3.13. On Windows:

```text
git clone https://github.com/tiffanymwr15/iso-42001-ai-kit.git
cd iso-42001-ai-kit
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python tools/validate_traceability.py
.venv\Scripts\python -m pytest
```

On macOS or Linux, use `python3.13` to create the environment and `.venv/bin/python` after that.

The validator checks that risks, controls, evidence, launch conditions, and findings still point at each other. The tests check that the documents match the data. GitHub runs both on every pull request. They show that the links hold, not that a control works.

**To repeat the monitoring run:**

```text
git clone https://github.com/tiffanymwr15/trust-agent.git ../trust-agent
git -C ../trust-agent checkout 8e99c57
.venv\Scripts\python tools/run_monitoring.py ../trust-agent --check
```

**To turn any trust-agent report into one you can share:**

```text
.venv\Scripts\python tools/build_monthly_report.py --report path/to/monthly.json --title "March 2027" --out march-2027
```

After a change in `data/`, rebuild the dashboard with `tools/build_dashboard.py`.

## All the documents

| Step | Documents |
| --- | --- |
| Decide | [Readiness decision](docs/00-readiness-decision.md) |
| Understand | [Inventory](docs/01-ai-system-inventory.md), [EU AI Act note](docs/02-eu-ai-act-classification.md), [AI policy excerpt](docs/03-ai-policy-excerpt.md), [scope](docs/04-aims-scope.md), [impact assessment](docs/05-ai-system-impact-assessment.md) |
| Plan | [Risk register](docs/06-risk-register.md), [treatment plan](docs/07-risk-treatment-plan.md), [Statement of Applicability](docs/08-statement-of-applicability.md) for all 38 controls, [crosswalk](docs/09-nist-ai-rmf-crosswalk.md) |
| Check | [Monitoring procedure](docs/13-monitoring-procedure.md), [evidence register](docs/10-evidence-register.md), [audit checklist](docs/11-internal-audit-checklist.md), [audit report](docs/11b-internal-audit-report-sample.md), [management review template](docs/12-management-review-template.md), [sample minutes](docs/12b-management-review-minutes-sample.md) |
| Improve | [Corrective actions](data/corrective_actions.csv), [production notes](docs/PRODUCTION_NOTES.md) |

The same records are in [`data/`](data) as CSV and YAML.

**[What a real organization would do differently](docs/PRODUCTION_NOTES.md)** covers counsel, real logs, output quality, supplier review, and certification.

The control titles were checked against a licensed copy of ISO/IEC 42001:2023. The standard's text is not in this repo. The kit paraphrases it.

## Where this sits

Three projects share one cast. The [privacy request pipeline](https://github.com/tiffanymwr15/privacy-request-pipeline) covers Fabledesk's own privacy requests. The CGEP patient-intake capstone covers Acme Health's intake API. This kit covers TicketScribe, and it changes neither of the others.
