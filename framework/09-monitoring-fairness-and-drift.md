# 9. Monitoring, fairness and drift

What has to be watched once a use case is running, who watches it, and what sends it back to be re-scored. Monitoring starts in the pilot (stage 3), runs through live use (stage 4) and feeds the quarterly review (stage 5) in [05](05-lifecycle-and-decision-rights.md).

Every threshold here is a starting point. Set the real ones when the evaluation set's pass mark is agreed (C07), from what the pilot shows, and record them in the register entry. A threshold nobody wrote down before launch is easy to move after a bad month. Legal references were checked on 13 December 2026.

## What each tier watches

| Check | Low | Medium | High |
|---|---|---|---|
| Accuracy against the evaluation set | | After any change | Monthly and after any change |
| Live sample of reviewed output | | Quarterly | Monthly |
| Health of the human review | | Quarterly | Monthly |
| Input and output drift | | Quarterly | Monthly, on a live dashboard (C15) |
| Fairness | | Where it informs a decision about a person | Quarterly where people are affected |
| Incidents and complaints | As they happen | As they happen | As they happen |
| Use and purpose | Quarterly | Quarterly | Quarterly |
| Supplier changes | As announced | As announced | As announced |
| Off switch test | | | Quarterly |

A low use case has no quarterly review control, but it still comes up in the quarterly cycle in [05](05-lifecycle-and-decision-rights.md). The owner confirms it is still in use, for the same purpose, on an approved tool, with no incidents. That takes five minutes.

## The checks

| Check | What is measured | Starting threshold | Owner | Control |
|---|---|---|---|---|
| Accuracy | The evaluation set re-run on the live configuration | Below the pass mark: roll back the change, or use the off switch if it is already live. More than 3 percentage points below the launch result, while still above the pass mark: investigate within a month. | Business owner | C07 |
| Live sample | A second person checks a sample of reviewed outputs: at least 20 a month or 5% (whichever is more) for high, 10 a quarter for medium | Error rate in the sample more than 1.5 times the error rate on the evaluation set: investigate. Any error that reached a client or a decision: log it as an incident. | Business owner | C08, C09 |
| Review health | How often reviewers accept the output unchanged, and how long a review takes | Reviewers accept more than 98% unchanged over a month while the live sample finds errors they passed, or median review time falls below half what the pilot set: review the review step | Business owner | C08, C11 |
| Input drift | The mix of inputs: types, lengths, languages, sources. Share of inputs unlike anything in the evaluation set. | More than 10% of a month's inputs unlike the evaluation set: add examples and re-run it. Population stability index on the input mix: 0.1 to 0.25 watch, above 0.25 act. | AI lead | C07, C15 |
| Output drift | Rates the use case should keep steady: flag rate, refusal rate, length, escalations to a person | A rate moves more than 25% from its pilot baseline for two weeks running (high) or a month (medium): investigate | AI lead | C15 |
| Fairness | Outcome and error rates by group (see below) | A group's favourable outcome rate below 80% of the best group's, or its error rate more than 1.25 times the overall rate: investigate. Need at least 30 cases in a group before drawing a conclusion. | Business owner | C14, C15 |
| Incidents | Every incident and complaint involving the use case, graded by severity (see below) | Any severity 1: decide on the off switch within one working day and re-score. Two severity 2 in a quarter: review at the next governance forum. | AI lead | C10, C17 |
| Personal data breach | Any breach involving the use case | Reported to the DPO the same day. The DPO decides whether to notify the ICO, which must happen within 72 hours of becoming aware. | Data protection officer | C12, C17 |
| Use and purpose | Who uses it, how much, and for what | Use for a purpose not in the register entry, or by a team not covered: re-score before it continues | Business owner | C05, C10 |
| Supplier changes | Notices from the supplier, as in [08](08-supplier-assurance.md) | Any model or version change: re-run the evaluation set before switching. Any other trigger in 08: re-assess the supplier. | AI lead | C02, C07 |
| Off switch | The off switch is used in a test and the fallback runs | Fails, or the fallback cannot cope with a normal day's volume: fix before the next month of live use | Business owner | C15 |

The business owner answers for every check on their use case. The owner column says who acts when a threshold is crossed. The AI lead runs the measurements and keeps the register, and compliance, the accountable senior manager and the governance forum see the results at the quarterly review of a high use case.

## Accuracy and drift

Accuracy against the evaluation set says whether the use case still does what it did at launch. Drift says whether the world it is used in still looks like the evaluation set. Both are needed. A use case can pass its evaluation set every month while the inputs move away from what the set covers, and then the pass means less each month.

Drift is usually one of three things:

- **The inputs change.** A new document type, a new client segment, longer emails, a different language.
- **The model changes.** A supplier update, or a change to the prompt or the retrieval index. This is why C07 is re-run after any change.
- **The people change.** Reviewers get used to the tool and check less. This is the review health check, and it is the drift most likely to cause harm, because the human check is what keeps most use cases below high tier. Risks R04 and R08 in the register are about exactly this.

The population stability index is a simple way to compare this month's mix of inputs with the baseline. The 0.1 and 0.25 bands are a common rule of thumb, not a standard. For a small use case, a table of counts by input type compared with the pilot month is enough.

## Fairness

Required where a use case affects people: where it informs, ranks or recommends an outcome for a person, or answers people directly. Bias testing before launch is part of C14. This is the same test run on live data.

**Which groups.** The firm does not usually hold protected characteristics for clients or applicants, and inferring them raises its own data protection questions. Use the groups the use case could plausibly treat differently and that are already in the data: document type and issuing country, name format, the script a name was written in, age band, channel. Take the DPO's advice before collecting or inferring anything new for fairness testing.

**What to compare.** The outcome that matters to the person (flagged or not, escalated or not, ranked high or low) and the error rate from the live sample. A group can have the same outcome rate as everyone else and still get more wrong answers.

**The thresholds.** The 80% ratio, the "four-fifths rule", comes from US employment practice. It is used here only as a screen, not a legal test. Under the Equality Act 2010 the question is whether a practice puts a group at a particular disadvantage and, if so, whether it is a proportionate means of achieving a legitimate aim. A threshold crossing means someone looks. It does not decide the answer. Small groups need pooling across quarters before any conclusion. 30 cases is a minimum, not a comfortable sample.

**If a gap is confirmed** and there is no legitimate reason for it, it is a severity 2 incident (severity 1 if people have already been harmed). The use case goes back to be re-scored, the evaluation set gets more examples from the affected group, and the DPIA is reviewed (C12). For FCA-regulated activity, also consider the Consumer Duty and the FCA's guidance on fair treatment of vulnerable customers.

## Incidents

Staff report problems to the AI lead the same day ([06](06-acceptable-use-policy.md)). The AI lead grades each one:

| Severity | Meaning | Examples |
|---|---|---|
| 1 | Harm reached a person, or a regulated communication went out wrong | A client acted on wrong account information; personal data shown to the wrong person; a decision made on a missed error |
| 2 | A near miss in a medium or high use case, or a confirmed fairness gap | A reviewer caught a serious error late; a group consistently flagged more often for no reason |
| 3 | A quality issue with no harm | A poor summary that a user corrected |

Complaints that mention AI are logged as incidents too. Data protection complaints must also go through the firm's complaints procedure, which the Data Protection Act 2018 (section 164A) has required since June 2026. Testing that route before launch is C17.

## What sends a use case back to be re-scored

Re-scoring means going back to stage 2 with a fresh intake form. [05](05-lifecycle-and-decision-rights.md) lists the triggers that change the six risk answers directly. Monitoring adds these:

| Trigger | Why it matters |
|---|---|
| Accuracy stays below the pass mark after a fix has been tried | The use case no longer does what it was approved to do |
| A confirmed fairness gap with no legitimate reason | The tier and controls assumed it treated people alike |
| Any severity 1 incident | Harm has happened and the controls did not prevent it |
| Review health fails two months running | The human check may now be in name only, which is what keeps "informs a decision" from being "decides" |
| Use for a new purpose, by a new team or on a new data source | The intake answers describe a different use case |
| A supplier change that alters any answer in [08](08-supplier-assurance.md) | The `data_location` answer, or the evidence behind it, may no longer hold |

Moving up a tier means meeting the extra controls before the change goes live, not after. If the use case cannot meet them quickly, the off switch is the safe default while the re-score happens.

## Worked example: UC-05 in its pilot

UC-05 (onboarding document checks) is high tier. Its pilot plan (C18) uses these checks, with the thresholds its [DPIA](../register/dpia-uc05-onboarding-document-checks.md) agreed:

- **Accuracy:** evaluation set run monthly. Missed mismatches are the costly error, so that part of the pass mark is strictest.
- **Review health:** for the first four weeks every document is also checked in full, and the comparison shows whether analysts still find mismatches the tool misses. After that, the share of fields accepted unchanged is watched monthly. This is the main measure against R08.
- **Fairness:** flag rate and false flag rate by document type, issuing country and name format, against the 80% and 1.25 screens. This is the measure against R09.
- **Exit criteria:** the pass mark is met each month, no group crosses a fairness threshold, review health passes, and there is no severity 1 incident. If any of these fail, the pilot does not move to live, and the DPIA is reviewed with the results.
