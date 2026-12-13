# 4. Data protection screening

A short screen to decide whether a use case needs a full data protection impact assessment (DPIA). It is a prompt for a conversation with the data protection officer (DPO). It is not legal advice and the DPO's view overrides it.

Every use case in the medium tier or above completes this (control C06).

## Questions

| # | Question | Yes / No |
|---|---|---|
| 1 | Does it use special category data, or data about criminal convictions? | |
| 2 | Does it evaluate, score, rank or profile people? | |
| 3 | Does its output influence a decision that matters to a person: a service, a price, a job, a complaint outcome? | |
| 4 | Is any significant decision made with no meaningful human involvement? | |
| 5 | Does it process data about children or people who may be vulnerable? | |
| 6 | Does it combine data from sources that were collected for different purposes? | |
| 7 | Would the people concerned be surprised to learn their data is used this way? | |
| 8 | Is personal data sent to a vendor, or outside the UK? | |
| 9 | Is it used at a scale where a mistake would affect many people? | |

## Result

- **All no:** record the screen and proceed under the medium controls.
- **Any yes:** take it to the DPO. Expect a full DPIA (control C12). In practice most AI use cases that touch personal data need one, because a new technology combined with any of the above is the kind of processing a DPIA exists for.
- **Yes to question 4:** the automated decision-making rules in the UK GDPR apply, and under this framework the use case is stopped until it is redesigned (see [02](02-scoring-model.md)).

## What a full DPIA needs from the project

The DPO owns the assessment. The project supplies the facts:

- What data goes in, where from, and what comes out
- Where it is processed and stored, by whom, and for how long
- The lawful basis, and why this use is necessary and proportionate
- What people are told, and how they exercise their rights
- The risks to people (not to the firm) and what reduces each one
- Who reviewed the output during testing and what they found

A completed example for UC-05, following the ICO's seven steps, is in [`register/dpia-uc05-onboarding-document-checks.md`](../register/dpia-uc05-onboarding-document-checks.md).
