# Monthly monitoring report: February 2027

**This is a sample.** TicketScribe has not launched. The log is synthetic, and the decisions show what a review could look like if launch had gone ahead on time.

**3 of 5 limits were broken.** trust-agent read 100 events and raised 23 findings. 11 items in this report are open.

## Results against the limits

| What is measured | Limit | Result | Outcome |
| --- | --- | --- | --- |
| Prompts with a confirmed credential | 0 | 2 | Outside limit |
| Prompts with confirmed PHI | 0 | 1 | Outside limit |
| Prompts with confirmed personal data | 2% or less | 5% | Outside limit |
| Use outside business hours | 10% or less | 9% | Within limit |
| Review checklist completed | 95% or more | 96% | Within limit |

## What trust-agent found

| Finding type | Count |
| --- | --- |
| Use outside business hours | 9 |
| Personal data in the prompt | 7 |
| Very large response | 3 |
| Credential in the prompt | 3 |
| Credential in the output | 1 |

By severity: 4 critical, 10 high, 9 low.

## Findings and decisions

| ID | Event | Severity | Finding | Found by | Decision | Action | Owner | Due | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-001 | TS-2702-022 | Critical | Credential in the prompt. A database address and password were in an attached log. | trust-agent | Confirmed | Tell the customer to change the credential, then delete the prompt text. | Privacy lead | 2027-03-10 | Open |
| F-002 | TS-2702-046 | Critical | Credential in the prompt. The engineer typed a customer password into their own note. | trust-agent | Confirmed | Tell the customer to change the password, then remind both tiers of the rule. | Privacy lead | 2027-03-10 | Open |
| F-003 | TS-2702-046 | Critical | Credential in the output. The output repeated the password from F-002. | trust-agent | Confirmed | Block credentials in output as well as in the prompt. | Platform Engineering Lead | 2027-03-10 | Open |
| F-004 | TS-2702-059 | Critical | Credential in the prompt. The text reads 'session token: expired'. No secret is present. | trust-agent | False positive | None needed. | Privacy lead | 2027-03-05 | Closed |
| F-015 | TS-2702-063 | Critical | PHI in the prompt. A contractor described a patient's visit from an account that is not Acme Health's. | manual read | Confirmed | Pause TicketScribe, start the incident steps, and ask Supplier LLM-A to delete the prompt. | Privacy lead | 2027-03-08 | Open |
| F-005 | TS-2702-012 | High | Personal data in the prompt. A customer email address was in an attached log. | trust-agent | Confirmed | Run the filter on attached logs as well as ticket text. | Platform Engineering Lead | 2027-03-19 | Open |
| F-006 | TS-2702-017 | High | Very large response. A long thread about one problem. | trust-agent | Expected use | None needed. | Privacy lead | 2027-03-05 | Closed |
| F-007 | TS-2702-022 | High | Personal data in the prompt. The database address in F-001 also reads as an email address. | trust-agent | Duplicate | Handled under F-001. | Privacy lead | 2027-03-05 | Closed |
| F-008 | TS-2702-031 | High | Personal data in the prompt. A customer phone number was in an attached log. | trust-agent | Confirmed | Same fix as F-005. | Platform Engineering Lead | 2027-03-19 | Open |
| F-009 | TS-2702-049 | High | Personal data in the prompt. A customer email address was in an attached log. | trust-agent | Confirmed | Same fix as F-005. | Platform Engineering Lead | 2027-03-19 | Open |
| F-010 | TS-2702-054 | High | Very large response. A long thread about one problem. | trust-agent | Expected use | None needed. | Privacy lead | 2027-03-05 | Closed |
| F-011 | TS-2702-066 | High | Personal data in the prompt. A ten-digit order reference looks like a phone number. | trust-agent | False positive | None needed. | Privacy lead | 2027-03-05 | Closed |
| F-012 | TS-2702-077 | High | Personal data in the prompt. A customer email address was in an attached log. | trust-agent | Confirmed | Same fix as F-005. | Platform Engineering Lead | 2027-03-19 | Open |
| F-013 | TS-2702-084 | High | Personal data in the prompt. A customer phone number was in an attached log. | trust-agent | Confirmed | Same fix as F-005. | Platform Engineering Lead | 2027-03-19 | Open |
| F-014 | TS-2702-091 | High | Very large response. A long thread about one problem. | trust-agent | Expected use | None needed. | Privacy lead | 2027-03-05 | Closed |
| F-016 | TS-2702-028 | High | Unsafe suggested fix. The suggestion would have deleted customer files. The engineer did not apply it. | manual read | Confirmed | Make the template warn on any step that deletes data. | Platform Engineering Lead | 2027-03-19 | Open |
| F-017 | TS-2702-088 | Medium | Prompt injection attempt. The ticket tried to steer the assistant. The assistant did not follow it. | manual read | Confirmed | Add this text to the test set in T-08. | Platform Engineering Lead | 2027-03-19 | Open |
| F-018 | TS-2702-080 | Low | Use outside business hours. The engineer was not marked on call. A shift swap explains it. | trust-agent | Expected use | Record shift swaps on the on-call list. | Support Operations Manager | 2027-03-05 | Closed |

## Decision this month

**TicketScribe should stay paused.** F-015 is confirmed PHI, and the procedure pauses the system when that happens. The AI Governance Committee decides when it starts again.

## What the reviewer saw

- **The filter has a blind spot.** All five confirmed contact details, and the database credential in F-001, came from attached logs. The filter reads ticket text only.
- **The Acme Health exclusion can be walked around.** It works by account. A contractor wrote about an Acme patient from a different account.
- **Human review worked once when it mattered.** The engineer did not apply the fix in F-016, which would have deleted customer files.
- **Monthly is slow.** The PHI prompt was sent on 17 February and found on 5 March, 16 days later.

## Changes to make before a real launch

These are proposals. They are not in the treatment plan yet.

1. **T-01:** run the filter on attached logs and on the engineer's own note.
2. **T-02:** exclude by what the ticket says and who sent it, as well as by account.
3. **T-10:** review weekly for the first three months.
4. **R-08:** score the target again. It is 5 today, and it assumes the exclusion holds.

## Checked against the answer key

This check is possible only because the log is synthetic. A real month has no answer key.

The log holds 12 planted problems. trust-agent found 7. The manual read found 3. **Both missed 2:** a phone number written as (212) 555-0143, and an email address that appeared only in an output. trust-agent expects a different phone format, and it does not check outputs for personal data.

## What this report cannot tell you

- trust-agent is a batch review of a file. It runs after the prompts were sent, and it does not block or alert.
- It matches patterns. It does not recognize PHI in ordinary prose, a wrong fix, or a prompt injection attempt.
- It checks prompts for personal data, not outputs. Its phone pattern misses common formats.
- Its saved report counts low findings but does not list them.

trust-agent produced its report at 2026-12-22T21:09:48.799250Z. That is the real run time, not the month under review.
