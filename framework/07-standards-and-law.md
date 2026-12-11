# 7. How this maps to standards and law

A short map, so a reader who knows one of these can find their way around. Checked in December 2026. Rules in this area are changing quickly, so confirm the current position before relying on any line here. None of it is legal advice.

## Frameworks

| Source | What it asks for | Where this pack covers it |
|---|---|---|
| NIST AI Risk Management Framework | Four functions: Govern, Map, Measure, Manage | Govern: [05](05-lifecycle-and-decision-rights.md), [06](06-acceptable-use-policy.md). Map: [01](01-intake-form.md). Measure: [02](02-scoring-model.md), control C07. Manage: [03](03-risk-tiers-and-controls.md), the risk register. |
| ISO/IEC 42001 (AI management systems) | A managed system: policy, roles, risk assessment, impact assessment, monitoring, improvement | The lifecycle, roles and quarterly review. This pack is a starting point for such a system, not a certified one. |

## UK

| Source | Relevance | Where |
|---|---|---|
| UK GDPR: data protection impact assessments | Needed where processing is likely to result in a high risk to people | [04](04-data-protection-screening.md), controls C06 and C12 |
| UK GDPR: automated decision-making (Articles 22A to 22D, in force from 5 February 2026) | Solely automated significant decisions are allowed with safeguards: information, the chance to make representations, human intervention and the ability to contest. Stricter where special category data is used. | The second stop rule and the note under it in [02](02-scoring-model.md), control C16 |
| Financial Conduct Authority | No AI-specific rulebook, as I understand it. Existing rules apply, including the Consumer Duty and senior manager accountability. | The "regulated activity" question, controls C08 and C13 |

## EU

| Source | Relevance | Where |
|---|---|---|
| EU AI Act | Risk-based: some practices are banned, and "high-risk" systems (which include some uses in employment and access to essential services) carry heavy obligations. It can apply to a UK firm whose systems or outputs are used in the EU. The start date for most high-risk obligations was moved in 2026 to 2 December 2027. | The tiers are in the same spirit but are this firm's own. UC-08 (CV shortlisting) is the kind of use the Act treats as high-risk. |

## What this pack is not

It is an operating model for deciding and controlling use cases. It does not cover model development, supplier due diligence in depth, or security testing of the platforms themselves. Those need their own processes.
