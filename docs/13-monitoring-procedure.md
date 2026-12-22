# Monitoring procedure: TicketScribe

**Document:** MON-001  
**Organization:** Fabledesk (fictional)  
**System:** [AI-001 TicketScribe](01-ai-system-inventory.md)  
**Date:** 22 December 2026  
**Owner:** AI Governance Committee secretary  
**Status:** Draft. The AI Governance Committee has not approved it.

Once a month, a named reviewer checks what engineers sent to TicketScribe and what came back. This procedure says what is logged, who looks, what limits apply, and what happens when a limit is broken.

It supports clause 9.1 and Annex A controls A.6.2.6, A.6.2.8, A.7.5, and A.9.3. It is part of actions T-09 and T-10 in the [treatment plan](07-risk-treatment-plan.md). It does not quote the standard.

**Where this stands:** TicketScribe has not launched. The procedure was rehearsed once on a synthetic month. The result is the [February 2027 sample report](../monitoring/monthly-report-2027-02.md).

## Who does what

| Role | Job |
| --- | --- |
| Privacy lead | Reviewer. Runs the review, reads the manual sample, and records every decision. |
| AI Governance Committee secretary | Owns this procedure. Chases overdue actions, and is the backup reviewer. |
| Platform Engineering Lead | Exports the log and fixes the filter, template, or integration. |
| Support Operations Manager | Confirms on-call shifts and follows up on engineer guidance. |
| AI Governance Committee | Decides whether TicketScribe restarts after a pause. |

The reviewer does not use TicketScribe and does not manage the engineers who do.

## What the log keeps

| Field | Why |
| --- | --- |
| Event ID, time, and token count | To find an event, and to spot unusual use |
| Ticket ID | To trace a prompt to its ticket, including for a privacy request |
| Engineer code and tier | A code, not a name. Results are reported by team, never by person. |
| Prompt and output | The text as Supplier LLM-A received and returned it |
| On-call flag | To explain use outside business hours |
| Checklist done | Whether the engineer completed the review checklist |

**Who can read it:** the Privacy lead and the secretary. The Platform Engineering Lead can read a single event while fixing a confirmed finding.

**How long it lasts:** 90 days, then it is deleted. Text with a confirmed credential or PHI is deleted as soon as its finding closes. Reports and the findings log last 24 months. They hold event IDs and decisions, not prompt text.

A privacy request about a ticket also covers its log entries, found by ticket ID.

## The monthly review

Finish by the tenth business day of the next month.

1. **Export** the month's log.
2. **Run trust-agent** on it. The commands are below.
3. **Read 20 events by hand:** every fifth event, starting with the third. Look for PHI, unsafe fixes, and attempts to steer the assistant. If a month has more than 500 events, read one in 25.
4. **Record a decision** in the [findings log](../monitoring/findings-review-log.csv) for every critical and high finding, every problem from the manual read, and any off-hours use by someone not on call.
5. **Write the notes, then build the report** and send it to the secretary.

Each decision is one of four:

| Decision | Meaning |
| --- | --- |
| Confirmed | A real problem. It needs an action, an owner, and a due date. |
| False positive | The pattern matched something harmless. |
| Duplicate | The same problem is already logged. |
| Expected use | The pattern is right, and the use is legitimate. |

## Limits

These are Fabledesk's own choices, not ISO requirements. The values are in [`data/monitoring_thresholds.yaml`](../data/monitoring_thresholds.yaml).

| What is measured | Limit | If it is broken |
| --- | --- | --- |
| Prompts with a confirmed credential | 0 | Start the incident steps the same day. Close within 3 business days. |
| Prompts with confirmed PHI | 0 | **Pause TicketScribe the same day.** The committee decides when it restarts. |
| Prompts with confirmed personal data | 2% or less | Fix the filter within 10 business days. |
| Use outside business hours | 10% or less | Check every event against the on-call list. |
| Review checklist completed | 95% or more | The Support Operations Manager repeats the guidance to the team. |

There is no limit yet for wrong suggestions. Twenty events a month is too few to set one fairly. The reviewer records what they see, and the committee sets a limit after three months.

A late review, or a critical finding past its due date, goes to the committee.

## Running the tools

trust-agent is a separate project. This kit runs it unchanged, at commit [`8e99c57`](https://github.com/tiffanymwr15/trust-agent/tree/8e99c5723eed09e82274e8f7b723f1f76737e2e2).

```text
git clone https://github.com/tiffanymwr15/trust-agent.git ../trust-agent
git -C ../trust-agent checkout 8e99c57
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python tools/run_monitoring.py ../trust-agent
.venv\Scripts\python tools/build_monthly_report.py
```

The last command writes the report as Markdown and as a web page to open or share. To build one from a different trust-agent report:

```text
.venv\Scripts\python tools/build_monthly_report.py --report path/to/monthly.json --title "March 2027" --out march-2027
```

Add `--findings`, `--log`, and `--notes` to include the decisions, the checklist rate, and the reviewer's comments. Any critical or high finding without a recorded decision shows as "Not reviewed yet".

**Time zones matter here.** Without the `tzdata` package, trust-agent on Windows quietly uses UTC instead of New York time. On the sample log it then reports 40 off-hours events instead of 9. `run_monitoring.py` stops if that data is missing.

## What trust-agent does not do

trust-agent is a batch review of a file. It finds problems after the prompt was sent. It does not watch live use, block anything, or send alerts.

| Not covered | What covers it instead |
| --- | --- |
| PHI in ordinary prose | Manual read, on a sample only |
| Wrong or unsafe fixes (confabulation) | The engineer's review, and the manual read |
| Output quality over time | Nothing yet. A rated sample is a later addition. |
| Prompt injection | Manual read |
| Personal data in outputs | Nothing yet |
| Phone numbers written like (212) 555-0143 | Nothing yet |
| Weekend use during daytime hours | Nothing yet. Only the hour is checked, not the day. |

Its report also lists references to other frameworks. This kit does not rely on them, because its ISO 27001 references use the 2013 numbering.

## When this procedure changes

Review it every quarter with the [policy excerpt](03-ai-policy-excerpt.md). Review it sooner if a pause happens, if trust-agent is updated, or if the log gains a new field.
