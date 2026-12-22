# Production notes: what a real organization would do differently

This kit is a worked example for a fictional company. The structure carries over to a real one. The proof does not, because nothing here has run for real.

**If I took this to a real organization, I would start here:**

1. Find the real tickets, contracts, and data flows, and test the inventory against them.
2. Build and test the filter and the exclusion before anything else (G-01).
3. Get supplier terms and customer obligations in front of counsel.
4. Have someone else run the internal audit.
5. Run the monthly review for a few months before talking to a certification body.

## What would change

| Area | In this kit | In a real organization |
| --- | --- | --- |
| The standard | One person read a licensed copy, and the kit paraphrases it. | The team works from its own licensed copy. Counsel reads the EU AI Act note, the health-data position, and every contract that touches ticket text. |
| Impact assessment | Written from the desk. | Talk to the support engineers, to customers, and to someone who can speak for the people named in tickets. Their answers can change the scores. |
| Risk scores | One person's judgment. | Several people score separately, then settle the differences. Incident history replaces some of the guessing. |
| Approvals | Fictional roles. | Named people with the authority to say no, and a record of what they read. |
| Logs | 100 synthetic events in one file. | The real prompt and output log, with access control, deletion that is tested, and a check that no event is missing. |
| Monitoring | trust-agent reads a file once a month, and a person reads 20 events. | Controls that act before the send, in the product. The batch review stays as a second look, and runs weekly at first. |
| Output quality | Not measured. The kit has no limit for wrong suggestions. | Engineers rate a sample every month against agreed criteria. A fixed test set runs again whenever the model or the template changes. |
| Supplier | Supplier LLM-A is invented. | Read its security reports, retention terms, training terms, and list of its own suppliers. Check them every year, and keep a plan for leaving. |
| Internal audit | The author audited their own work, and the report says so. | An auditor with no stake in the result, who interviews people and tests controls that are running. |
| Evidence | Files in a Git repo. | A system with access control and retention rules. Signed terms and training records do not belong in a public repo. |

## What the tests here do not prove

The checks on GitHub show that the documents and the data agree. They catch a control with no evidence entry, or a condition with no owner.

They cannot tell whether evidence is good, whether a control works, or whether a score is right. A person has to judge that.

## Before asking for certification

Certification is a decision by an outside certification body. This kit does not claim to be ready for it. A real organization would first need:

- The controls running, with records from normal use rather than from a rehearsal
- An independent internal audit, with its corrective actions checked and closed
- A management review held by real management
- Every system in the scope covered, not one
- An accredited certification body, which usually audits in two stages: the documents first, then the practice

## What I would keep

- One thread from impact to risk to action to control to evidence
- Conditions that name an owner, a date, and the proof that closes them
- A gap written down as a gap
- A rehearsal before launch. It found problems the documents did not.
