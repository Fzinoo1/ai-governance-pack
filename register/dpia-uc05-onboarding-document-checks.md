# DPIA: UC-05 Onboarding document checks

> **Worked example, not legal advice.** Harbour & Vane Wealth, its people, systems, volumes, dates and every other detail here are invented. This shows what a completed data protection impact assessment for UC-05 could look like. A real one needs the firm's own facts and its data protection officer's judgement. Legal references were checked on 13 December 2026.

The structure follows the seven steps of the ICO's sample DPIA template. It is control C12 for UC-05, and the risks in it line up with the risk register (R08 and R09) and the required controls in [`assessments.md`](assessments.md).

| Item | Value |
|---|---|
| Controller | Harbour & Vane Wealth (invented) |
| DPO | Data protection officer |
| Version | 1.0, 11 December 2026 |
| Lifecycle stage | 2. Assess, before the pilot (stage 3) |

## From the register

The DPIA does not re-score the use case. It takes these facts from the register and assesses the processing behind them.

| Item | Value |
|---|---|
| Use case | UC-05 Onboarding document checks |
| Business owner | Head of Onboarding |
| Value | 7 of 10 |
| Feasibility | 6 of 9 |
| Risk tier | High |
| Rule that set the tier | Feeds a regulated decision about a person |
| Decision | Pilot with full controls |
| Required controls | 18 (C01 to C18) |
| Risks in the register | R08, R09 |

## Step 1: Identify the need for a DPIA

**What the project does.** When someone applies to become a client, they upload identity and address documents. Today an onboarding analyst reads each document, types the details into the case file and compares them with the application by eye. UC-05 adds a tool that reads the documents, extracts the details and flags any mismatch with the application. The analyst still checks the documents and makes the decision. The tool never approves or rejects anyone.

**Why a DPIA is needed.** The data protection screening (control C06) was completed on 4 November 2026. Its answers:

| # | Screening question | Answer |
|---|---|---|
| 1 | Special category or criminal convictions data? | No. Documents carry a photograph, but no facial matching is done, so it is not biometric data. |
| 2 | Evaluates, scores, ranks or profiles people? | Yes. It judges whether a document matches an application. |
| 3 | Influences a decision that matters to a person? | Yes. Whether they can become a client. |
| 4 | Significant decision with no meaningful human involvement? | No. An analyst decides. |
| 5 | Children or people who may be vulnerable? | Yes, possibly. Some applicants are elderly or in difficult circumstances. Children are out of scope (see step 2). |
| 6 | Combines data collected for different purposes? | No. Documents and application are collected for the same check. |
| 7 | Would people be surprised? | Possibly, without a notice. Addressed in step 4. |
| 8 | Sent to a vendor or outside the UK? | No new vendor. Processed in our own cloud tenancy in a UK region. |
| 9 | Used at a scale where a mistake affects many people? | Moderate. About 2,400 applications a year. |

Three yes answers send it to the DPO under [04](../framework/04-data-protection-screening.md). It also meets two items on the ICO's list of processing that needs a DPIA: innovative technology, and decisions about access to a service that rely to any extent on automated processing. The use case is high tier, so a full DPIA is required anyway (control C12).

## Step 2: Describe the processing

**Nature.**

1. The applicant uploads documents through the existing onboarding portal. They are stored in the onboarding case system, as now.
2. The tool reads each document in our cloud tenancy (UK region). It extracts a fixed list of fields: full name, date of birth, address, document type, document number, issuing country and expiry date.
3. It compares those fields with the application form and lists each mismatch with its reason, for example "date of birth differs" or "address document older than three months".
4. The analyst sees the document, the extracted fields and the flags side by side. They confirm or correct each field, then make the onboarding decision as now.
5. The confirmed fields, the flags, the analyst's corrections and their decision are written back to the case file. Inputs, outputs and the reviewer are logged (control C09).

The model runs inside our tenancy. It is not trained or fine-tuned on client documents. The cloud platform is an existing processor under an existing contract, and the model service was assessed against [08](../framework/08-supplier-assurance.md) before approval (control C02): it keeps no inputs and does not train on them.

Sanctions and politically exposed person screening, fraud checks and the risk rating stay in their existing systems. The tool does not detect forged documents and does not compare faces.

**Scope.**

- **People:** applicants, joint applicants, trustees and beneficial owners who must be verified. About 200 applications a month, each with two to four documents.
- **Data:** the fields listed above, plus whatever else is visible on the page while the tool reads it (a photograph, a signature, transactions on a bank statement). Only the listed fields are extracted and stored. The tool keeps no copy of the image.
- **Not in scope:** documents for children, such as those for a junior ISA, go to an analyst without the tool. So do powers of attorney and court orders.
- **Retention:** customer due diligence records are kept for five years after the client relationship ends, as the Money Laundering Regulations 2017 require (regulation 40), then deleted. How long to keep records of declined applicants is a question for the firm's DPO. Technical logs holding document images are deleted after 30 days.
- **Where:** applicants from the UK and abroad. Documents come from many countries.

**Context.** Applicants expect an identity check when they open an account. They may not expect software to read their documents. Some are older clients moving their savings, and some have documents that the tool may handle less well: non-UK documents, names transliterated from other scripts, single names, recent name changes, or no utility bill in their own name. Document reading by machine is well established. Using a general model to compare documents with an application is newer. Public concern centres on automated decisions and on unequal accuracy across groups, both of which this DPIA addresses.

**Purposes.** To meet our customer due diligence duties more quickly and more consistently. For applicants: fewer requests for the same document and faster onboarding. For the firm: about 180 analyst hours a month saved, and fewer keying errors in case files. The intended effect on people is no change in who is accepted, only in how quickly and accurately they are checked.

## Step 3: Consultation process

| Who | How | What changed as a result |
|---|---|---|
| Onboarding analysts (users) | Two workshops and a review of the screen design | The analyst must confirm each field, not accept all flags at once (risk 1) |
| Money laundering reporting officer | Review of scope and the decision step | Confirmed the tool supports, and does not replace, the due diligence decision |
| Compliance | Review against the Consumer Duty and senior manager accountability | Asked for the exit criteria of the pilot to include complaint levels |
| Information security | Review of the tenancy, access and logging | Access to logs limited to the onboarding team and the AI lead |
| Data protection officer | Advised throughout. Summary in step 7. | Asked for risks 3 to 7 to be assessed here as well as R08 and R09 |
| Clients | Eight clients who onboarded in the past year were shown the notice wording and asked whether it was clear and what worried them | Notice now says a person makes every decision. Two had assumed a computer might reject them. |

One client asked for a way to opt out of the tool. We have not offered one, and step 7 records why.

New applicants cannot be consulted before they apply, so the eight recent clients stand in for them.

## Step 4: Assess necessity and proportionality

**Lawful basis.** Legal obligation (UK GDPR Article 6(1)(c)): we must verify the identity of clients under regulations 27 and 28 of the Money Laundering Regulations 2017. The tool is a means of doing that check, not a new purpose. No special category data is processed (step 1, question 1).

**Does it achieve the purpose?** Only if it is accurate enough, which is why the pilot exists. The evaluation set (control C07) holds 600 specimen and synthetic documents across 14 document types. It deliberately includes non-UK documents and difficult name formats. The pass mark was agreed before anyone saw results: 98% field accuracy on name, date of birth and address, at least 99% of planted mismatches caught, and no more than 10% of clean documents flagged. Missing a mismatch is the more costly error, so that threshold is the strictest.

**Is there another way?**

- *Keep the manual check.* It works, but it is slow and keying errors are common. It stays as the fallback and is what the off switch (control C15) returns to.
- *A certified digital identity service.* HM Treasury guidance from February 2026 allows these to be used for due diligence. We set this aside for now: many of our applicants are trustees, beneficial owners or hold non-UK documents, and a digital identity does not cover the address and source checks we also need. To be reconsidered at the end of the pilot.

**Function creep.** The purpose is recorded in the register entry (control C05). Regulation 41 of the Money Laundering Regulations limits due diligence data to preventing money laundering, terrorist financing or proliferation financing, so extracted data is not used for marketing, profiling or anything else. Any new use, such as facial matching or reading other document types, is a change to the risk answers and is re-scored before it goes live ([05](../framework/05-lifecycle-and-decision-rights.md)). The evaluation set is built from specimen and synthetic documents, not client files.

**Data quality and minimisation.** Only the listed fields are extracted. The analyst corrects any field that is wrong, and the correction is logged, so the case file holds what the analyst confirmed, not what the tool read.

**Information for individuals.** The privacy notice and the onboarding page (control C16) say:

> We use software to read the identity and address documents you send us and point out anything that does not match your application. A member of our onboarding team checks your documents and makes every decision. If you have a question or would like to speak to someone, reply to your onboarding email or call the onboarding team.

**Rights.** Access and rectification are handled as now, and a corrected field is corrected in the case file. The right to object does not apply to processing under a legal obligation. Articles 22A to 22D of the UK GDPR, on solely automated decisions, are not engaged because the analyst decides, has the authority to decide either way and reviews the documents before the decision takes effect. The ICO's final guidance on automated decision-making (December 2026) says token or rubber-stamp review does not count as human involvement. Risk 1 and risk 3 are about exactly that, and the measures in step 6 are there to keep the analyst's review real. Complaints go through the firm's data protection complaints procedure, which the Data Protection Act 2018 (section 164A) has required since June 2026. The route was tested for this use case (control C17).

**Processors and transfers.** No new processor. The cloud platform's contract includes Article 28 terms. Data is processed and stored in the UK. No international transfer is planned. Support access by the platform provider is governed by the existing contract and was checked under [08](../framework/08-supplier-assurance.md).

## Step 5: Identify and assess risks

Risks are to the people whose data is processed, not to the firm. Each uses the register's 1 to 5 scales, read into the ICO's words like this:

- **Likelihood:** 1 or 2 remote, 3 possible, 4 or 5 probable.
- **Severity:** 1 or 2 minimal, 3 significant, 4 or 5 severe.
- **Overall** (likelihood × severity): 1 to 6 low, 8 to 12 medium, 15 to 25 high.

Risks 1 and 2 are R08 and R09 in the risk register, with the same scores. Risks 3 to 7 are data protection risks of the processing as a whole. They are tracked in this DPIA and reviewed with it, not in the register (see step 7).

| # | Source of risk and impact on people | Register | Likelihood | Severity | Overall |
|---|---|---|---|---|---|
| 1 | A mismatch on an identity document is missed because the analyst relies on the tool and stops checking. Someone could open an account using another person's identity, and that person is harmed. | R08 | Possible (3) | Severe (5) | High (15) |
| 2 | Checks are less accurate for some document types or name formats. Applicants with non-UK documents or names from other scripts are flagged more often, asked for more documents and onboarded later. This may amount to indirect discrimination. | R09 | Possible (3) | Severe (4) | Medium (12) |
| 3 | A false flag leads to an application being delayed or declined without a real human review, so the decision is in effect automated and the person loses the safeguards that go with that. | None | Possible (3) | Severe (4) | Medium (12) |
| 4 | Applicants are not told software reads their documents, or cannot see how to reach a person or challenge the outcome. | None | Possible (3) | Significant (3) | Medium (9) |
| 5 | Extracted details or document images are kept longer than needed, in the tool's working files or logs. | None | Possible (3) | Significant (3) | Medium (9) |
| 6 | Identity documents are accessed without authorisation through the tool or its logs and used for fraud. | None | Remote (2) | Severe (5) | Medium (10) |
| 7 | Extracted data is reused for another purpose, such as marketing, profiling or testing other tools. | None | Remote (2) | Significant (3) | Low (6) |

## Step 6: Identify measures to reduce risk

| # | Measures to reduce or eliminate the risk | Controls | Effect on risk | Residual risk | Approved |
|---|---|---|---|---|---|
| 1 | Analyst confirms each field against the document, not the flag list as a whole. For the first four weeks of the pilot, analysts check every document in full and their findings are compared with the tool's. Evaluation set with a strict pass mark for missed mismatches. Spot checks of reviewed cases and monitoring of how often analysts accept the tool's output unchanged. Compliance and the accountable senior manager sign off before the pilot. | C07, C08, C09, C11, C13, C14, C15, C18 | Reduced | Remote (2), Severe (4): Medium (8) | Yes |
| 2 | Evaluation and bias testing broken down by document type, issuing country and name format, before the pilot and at each change. The same breakdown is monitored live, using the starting thresholds in framework document 09. Pilot exit criteria include no group falling below them. This DPIA is reviewed at the end of the pilot. | C07, C12, C14, C15, C18 | Reduced | Remote (2), Significant (3): Low (6) | Yes |
| 3 | Only an analyst can decline or ask for more documents, and the screen requires a reason in their own words. Analysts are trained that a flag is a prompt to look, not a finding. Declines are spot checked. Off switch returns the team to the manual check. | C08, C09, C11, C15, C16, C17 | Reduced | Remote (2), Severe (4): Medium (8) | Yes |
| 4 | Notice wording in step 4, tested with clients. Route to a person and the complaints procedure tested before launch. | C11, C16, C17 | Reduced | Remote (2), Minimal (2): Low (4) | Yes |
| 5 | The tool keeps no copy of the image. Technical logs deleted after 30 days, with deletion checked at the quarterly review. Case file retention follows the existing schedule. | C02, C09, C10 | Reduced | Remote (1), Significant (3): Low (3) | Yes |
| 6 | Processing stays in our tenancy on the approved platform. Access to logs limited to the onboarding team and the AI lead, and itself logged. Incident route tested before launch. | C02, C09, C17 | Reduced | Remote (1), Severe (5): Low (5) | Yes |
| 7 | Purpose recorded in the register. Any new use is re-scored before it goes live. Evaluation set built from specimen and synthetic documents. | C05, C07, C10, C13 | Reduced | Remote (1), Significant (3): Low (3) | Yes |

All 18 high-tier controls apply to UC-05. The table lists the ones each measure relies on most.

No risk is high after these measures, so prior consultation with the ICO (UK GDPR Article 36) is not needed.

## Step 7: Sign off and record outcomes

| Item | Name, position, date | Notes |
|---|---|---|
| Measures approved by | Head of Onboarding, 11 December 2026 | Actions added to the pilot plan, each with an owner and a date |
| Residual risks approved by | Accountable senior manager and compliance, 11 December 2026 | No residual high risk. Risks 1 and 3 remain medium and are accepted for the pilot only. This is the sign-off for control C13. |
| DPO advice provided | Data protection officer, 9 December 2026 | Summary below |
| DPO advice accepted or overruled by | Head of Onboarding, 11 December 2026 | Accepted in full |
| Consultation responses reviewed by | Data protection officer, 9 December 2026 | One departure from clients' views, explained below |
| This DPIA will be kept under review by | Data protection officer | At the end of the pilot, at each quarterly review (control C10) and whenever the use case is re-scored |

**Summary of DPO advice.** The processing can proceed as a pilot (control C18), not as a live service. Before the pilot starts: the evaluation set must meet its pass mark, the bias test breakdown in risk 2 must be complete, and the notice must be live. Before moving to stage 4: the full-check comparison in risk 1 must show analysts are still finding mismatches the tool misses, and the DPIA must be reviewed with the pilot results. Risks 3 to 7 are recorded here rather than in the AI risk register. The DPO asked the governance forum to decide whether the register should hold data protection risks of this kind in future.

**Departure from consultation.** One client asked to opt out of the tool. We have not offered an opt-out. Every application is reviewed by an analyst who sees the original documents, so an opt-out would change who reads the document first, not who decides. The processing is under a legal obligation, so the right to object does not apply. Anyone who has concerns can speak to a person through the route in the notice.

**Outcome.** Approved to proceed to pilot (stage 3) with the measures in step 6. Not approved for live use. The next review is at the end of the eight-week pilot.
