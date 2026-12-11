# 3. Risk tiers and controls

Controls are cumulative. A medium use case needs every low control as well, and a high one needs all eighteen. The control IDs here match the code and the register.

## Low: internal, no personal data, a person uses the output themselves

| ID | Control | Evidence |
|---|---|---|
| C01 | Named business owner | Role recorded in the register |
| C02 | Approved tool and approved data location | Tool is on the approved list |
| C03 | Acceptable use policy read and accepted by every user | Acceptance recorded |
| C04 | User checks the output before using it | Stated in user guidance |
| C05 | Entry in the use-case register | Register entry |

## Medium: personal data, regulated work or client-facing output with a human check

| ID | Control | Evidence |
|---|---|---|
| C06 | Data protection screening completed and filed | Screening form ([04](04-data-protection-screening.md)) |
| C07 | Evaluation set with an agreed pass mark, run before launch and after any change | Test set, results and pass mark |
| C08 | Named human reviews output before it leaves the team or reaches a client | Review step in the process, reviewer recorded |
| C09 | Inputs, outputs and the reviewer are logged | Log sample |
| C10 | Quarterly review of quality, incidents and use | Review notes |
| C11 | Guidance and training for users | Guide, attendance |

## High: affects outcomes for people, reaches clients unreviewed, or acts alone

| ID | Control | Evidence |
|---|---|---|
| C12 | Full data protection impact assessment, signed off by the data protection officer | Signed assessment |
| C13 | Sign-off by compliance and the accountable senior manager | Signed approval |
| C14 | Adversarial and edge-case testing, including bias testing where people are affected | Test report |
| C15 | Live monitoring with thresholds and an off switch | Dashboard, thresholds, tested off switch |
| C16 | People are told when AI is involved and how to reach a human | Notice wording, escalation route |
| C17 | Incident and complaint route tested before launch | Test record |
| C18 | Pilot with a small group first, with exit criteria | Pilot plan and results |

## Stop

No set of controls makes the design acceptable. The owner redesigns it, usually by putting a person back into the decision or moving the data, and submits it again. In the worked example, "Automatic onboarding decisions" (UC-07) is stopped, and the same idea with an analyst making the decision (UC-05) goes ahead as a pilot.

## Two controls worth explaining

**C07, the evaluation set.** A fixed set of realistic inputs with the answers you expect, and a pass mark agreed before anyone sees the results. It is run before launch and again after any change to the prompt, the model or the data. Without it, "it seems to work" is the only evidence there is.

**C08, human review.** A review only counts if the reviewer could plausibly catch the error. A fluent draft is easy to skim, so the review step needs time allowed for it, a named reviewer, and spot checks of reviewed items. Risk R04 in the register is about exactly this.
