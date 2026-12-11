# 2. Scoring model

Three scores and one decision. Every rule is written out here and implemented line for line in [`src/governance/score.py`](../src/governance/score.py), with tests. Nothing is weighted by judgement at scoring time, so two people scoring the same form get the same result.

## Value (0 to 10)

| Part | Points |
|---|---|
| Hours saved a month | under 10: 1, 10 to 39: 2, 40 to 99: 3, 100 to 249: 4, 250 or more: 5 |
| People affected | under 25: 0, 25 to 99: 1, 100 or more: 2 |
| Quality or risk benefit | 0 to 3, as answered |

Time saved is banded on purpose. The estimates are rough, and bands stop a confident guess of 400 hours from beating an honest 250.

## Feasibility (3 to 9)

Data readiness + simplicity + ease of change, each 1 to 3.

## Risk tier

Each rule below either applies or does not. The use case takes the highest tier of any rule that applies, and the register records which rules those were.

| Tier | Rule |
|---|---|
| **Stop** | Data would be processed somewhere unapproved |
| **Stop** | It makes a significant decision about a person with no human involved |
| **High** | It uses special category data |
| **High** | It ranks or recommends an outcome for a person |
| **High** | Its output reaches clients with no human review |
| **High** | It takes actions in other systems without approval |
| **High** | It feeds a regulated decision about a person |
| **Medium** | It uses personal data |
| **Medium** | Its output reaches clients after human review |
| **Medium** | It informs a decision about a person (not a regulated one) |
| **Medium** | It supports a regulated activity |
| **Medium** | It takes actions in other systems after approval |
| **Medium** | Personal or client data is processed by a vendor |
| **Low** | None of the above |

Risk is not averaged or traded off against value. One high-risk feature makes the use case high risk, however useful it is.

### A note on the second stop rule

UK law does not ban solely automated decisions outright. Since February 2026 the UK GDPR has allowed them with safeguards: people must be told, be able to make representations, get human intervention and be able to contest the decision. Tighter limits apply where special category data is used.

The stop rule here is this firm's policy, and it is stricter than the law on purpose. A firm at the start of its AI work has not yet built those safeguards or shown they work. The rule should be reviewed once it has, and that review is a decision for the governance forum, not for a project team.

## Decision

| Condition | Decision |
|---|---|
| Any stop rule applies | **Do not proceed as designed.** Redesign so the rule no longer applies. |
| Value 6+, feasibility 6+, low or medium risk | **Do now** |
| Value 6+, feasibility 6+, high risk | **Pilot with full controls** |
| Value 6+, feasibility under 6 | **Prepare.** Worth doing, but fix data, complexity or change first. |
| Value under 6, low risk, feasibility 7+ | **Quick win.** Let the team run it under the low-tier controls. |
| Anything else | **Backlog** |

The thresholds are a starting point. Change them in one place (`decide` in `score.py`), and the tests and the whole register update to match.

## What the model does not do

- It does not estimate cost. Add licence and build cost at the "Do now" and "Pilot" stage, when someone has looked at the design.
- It does not replace the conversation. A score gets an idea to the right meeting with the right people in it.
