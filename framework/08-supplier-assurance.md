# 8. Supplier assurance for AI models and services

A checklist for any third party whose AI model or service a use case relies on: a model provider, a platform that hosts models, or a product with AI built in. It decides what "approved" means in the intake form's `data_location` answer and in control C02.

The AI lead runs it. The data protection officer answers for questions 1 to 6 and 10, information security for question 7, and the business owner for questions 8, 9, 11 and 12. It is not full due diligence: financial standing, contract negotiation and on-site audit are for procurement and legal. Legal and standards references were checked on 13 December 2026.

## How it fits the scoring

A supplier is approved **for a risk tier**, not in general. A supplier approved for medium use cases is not automatically approved for high ones.

- If the supplier passes every question for the use case's tier, the intake answer is `approved_vendor` (or `tenant`, if the model runs in our own environment under an existing platform contract).
- If any answer blocks at that tier, the supplier is not approved for this use case. The answer becomes `unapproved`, which is a stop rule ([02](02-scoring-model.md)). The fix is a better answer from the supplier, a different supplier, or a redesign that lowers the tier.
- A model that runs in our own environment still comes from someone. The cloud platform and the model service behind it go through this checklist once, when they are first approved.

## The questions

| # | Question | Evidence that answers it | Answer that blocks |
|---|---|---|---|
| 1 | What does the supplier keep? Prompts, files, outputs, logs, and for how long, including any copies kept for abuse monitoring. | Data processing terms, product documentation, the retention setting in our admin console | Keeps our data with no stated limit, or for longer than our retention schedule allows |
| 2 | Does it use our inputs or outputs to train or improve any model, or let its staff read them? | A contract term that it will not, and our account settings confirming it | Trains on our data, or reserves the right to, with no contractual opt-out |
| 3 | Is it acting as our processor, with written terms? | Signed data processing agreement with UK GDPR Article 28 terms | No Article 28 terms, or it claims to be a controller of what we send it |
| 4 | Who are its sub-processors, and will it tell us before adding one? | Published sub-processor list, notice period and a right to object in the contract | Will not name its sub-processors or give notice of changes |
| 5 | Where is data processed, stored and accessed from, including for support? What protects any transfer out of the UK? | Named regions, and the transfer mechanism: UK adequacy regulations (including the UK Extension to the EU-US Data Privacy Framework, if the supplier is certified), the IDTA or the UK Addendum to the EU clauses, with our transfer risk assessment | Processes or accesses personal data outside the UK with no transfer mechanism, or will not say where |
| 6 | Can we delete our data on request and at the end of the contract, backups included? | Deletion terms, a deletion timescale, and confirmation in writing at exit | Cannot delete on request, or will not confirm deletion |
| 7 | What independent security evidence is there? | ISO/IEC 27001:2022 certificate from an accredited body whose scope covers this service, or a SOC 2 Type II report covering the last 12 months (with a bridge letter for any gap), plus a recent penetration test summary. Read the exceptions in the SOC 2 report and the controls it says we must run ourselves. | Neither, and no equivalent independent evidence |
| 8 | What is documented about the model: intended use, known limits, evaluation results? | Model card or system card, published evaluations, usage policies | Nothing that lets us design our own evaluation (C07) and edge-case testing (C14) |
| 9 | Will we be told before the model changes? Can we fix a version? | Versioned model names, a deprecation policy with a notice period, a change log | The model behind a name can change without notice and no version can be fixed |
| 10 | Will it tell us about incidents? | A contract term to notify personal data breaches without undue delay (we have 72 hours to tell the ICO), plus a named contact and a route for security and model safety incidents | No commitment to notify breaches |
| 11 | Is it available enough for how we use it? | Service level, status page history, support hours, rate limits | No service level or status reporting where the process cannot simply wait or fall back to people |
| 12 | Can we leave? | Export of our data and configuration, termination rights if terms change, our prompts and evaluation set held by us, a written exit plan | No way to get our data out, or no right to end the contract if terms change |

## Which answers block at each tier

The tier is the use case's tier from the scoring. A stopped use case cannot proceed whatever the supplier says.

- **Blocks:** the supplier is not approved for a use case at this tier until the answer changes.
- **Condition:** approved, with a written condition, an owner and a date, recorded in the register entry (C05) and checked at the quarterly review (C10).
- **Record:** note the answer, no further action.

| # | Topic | Low | Medium | High |
|---|---|---|---|---|
| 1 | Data kept | Condition | Blocks | Blocks |
| 2 | Training on our data | Condition | Blocks | Blocks |
| 3 | Processor terms | Condition | Blocks | Blocks |
| 4 | Sub-processors | Record | Condition | Blocks |
| 5 | International transfers | Record | Blocks | Blocks |
| 6 | Deletion | Record | Condition | Blocks |
| 7 | Security evidence | Condition | Blocks | Blocks |
| 8 | Model documentation | Record | Condition | Blocks |
| 9 | Notice of model changes | Record | Condition | Blocks |
| 10 | Incident notification | Condition | Blocks | Blocks |
| 11 | Availability | Record | Record | Condition |
| 12 | Exit | Record | Condition | Blocks |

A row never gets more lenient as the tier rises. A test checks this.

Notes on the low column. A low use case has no personal data (see [02](02-scoring-model.md)), so most data protection questions do not apply. The usual condition is that user guidance says what may and may not be pasted in, and that only firm information already cleared for that supplier is used. Question 7 still matters at low because confidential firm information is still at stake.

Notes on the high column. Question 9 blocks because control C07 says the evaluation set is re-run after any change to the model. If the model can change silently, nobody knows when to re-run it. Question 12 blocks because a high use case needs an off switch (C15), and the fallback must still work if the supplier goes away.

## Regulated activity and outsourcing

If the use case supports a regulated activity, compliance also decides whether the arrangement is outsourcing under the FCA's rules (SYSC 8, where it applies to the firm) and whether it supports an important business service under the operational resilience rules (SYSC 15A, where they apply). If so, the FCA's expectations on oversight, audit access and exit plans apply in full, and this checklist is only part of the evidence. Some large suppliers are overseen directly under the UK critical third parties regime. That does not move any responsibility away from the firm.

## When to re-assess

On a fixed cycle:

- **High:** every year, and before any pilot moves to live.
- **Medium:** every year.
- **Low:** every two years.

And straight away when:

- The supplier announces a new model, a version is retired, or its terms of service or data processing terms change
- A sub-processor is added or the processing location changes
- The supplier reports a security incident or personal data breach, or one is reported publicly
- An ISO/IEC 27001 certificate lapses or the latest SOC 2 report is more than 12 months old with no bridge letter
- The legal basis for a transfer changes. The UK Extension to the EU-US Data Privacy Framework rests on UK regulations, and a challenge to the EU framework (Latombe) is still before the Court of Justice of the EU. A ruling against it would not end the UK Extension automatically, but would be a reason to re-check.
- A use case at a higher tier wants to use the supplier

A re-assessment that changes an answer for a live use case is also a re-scoring trigger ([05](05-lifecycle-and-decision-rights.md), [09](09-monitoring-fairness-and-drift.md)).

## Worked example: Fieldfare Models

> **Invented.** Fieldfare Models Ltd is a fictional model provider. Its answers are made up to show how the checklist is applied.

Harbour & Vane assessed Fieldfare for UC-06 (client portal chatbot), which is high tier and processes client data through a vendor.

| # | What Fieldfare said and showed | Result at high |
|---|---|---|
| 1 | Business accounts keep prompts and outputs for 30 days for abuse monitoring, then delete them. A zero-retention option is available on request. | Pass, with zero retention switched on before approval |
| 2 | Contract says business data is never used for training. Staff read content only to investigate abuse. | Pass |
| 3 | Signed data processing agreement with Article 28 terms | Pass |
| 4 | Published list of four sub-processors, 30 days' notice of changes, right to object | Pass |
| 5 | Processing in the US. Fieldfare is certified under the UK Extension to the Data Privacy Framework. Transfer risk assessment completed by the DPO. | Pass |
| 6 | Deletion within 30 days of contract end, confirmed in writing | Pass |
| 7 | ISO/IEC 27001:2022 certificate in scope and in date. SOC 2 Type II report period ended 14 months ago. | Pass on the ISO certificate. Condition: the new SOC 2 report is reviewed when it is issued, due in three months, with a bridge letter covering the gap until then. |
| 8 | System card with intended use, limits and evaluation results | Pass |
| 9 | Versioned models, 60 days' notice before a version is retired | Pass. The version is fixed in our configuration, and C07 is re-run within the notice period. |
| 10 | Breach notification within 48 hours in the contract | Pass |
| 11 | 99.9% monthly availability target, public status page | Condition: the chatbot shows a contact form and phone number when Fieldfare is down |
| 12 | Full export of conversation logs and configuration. Termination if terms change materially. | Pass. Our own exit plan, naming a second provider tested against the same evaluation set, is written before UC-06 goes live. |

**Outcome.** Approved for UC-06 at high tier, with two conditions recorded against the register entry. UC-06 is at "Prepare" in the register, so the availability fallback and the exit plan must be in place before its pilot, not now. Next full review: in a year, or on any trigger above.
