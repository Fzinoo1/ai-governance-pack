# 7. How this maps to standards and law

A short map, so a reader who knows one of these can find their way around. Checked on 13 December 2026. Rules in this area are changing quickly, so confirm the current position before relying on any line here. None of it is legal advice.

## Frameworks

| Source | What it asks for | Where this pack covers it |
|---|---|---|
| NIST AI Risk Management Framework | Four functions: Govern, Map, Measure, Manage | Govern: [05](05-lifecycle-and-decision-rights.md), [06](06-acceptable-use-policy.md). Map: [01](01-intake-form.md). Measure: [02](02-scoring-model.md), control C07. Manage: [03](03-risk-tiers-and-controls.md), the risk register. Third-party risk (Govern 6, Manage 3): [08](08-supplier-assurance.md). Monitoring in production and fairness (Measure 2.4, Measure 2.11, Manage 4.1): [09](09-monitoring-fairness-and-drift.md). |
| ISO/IEC 42001 (AI management systems) | A managed system: policy, roles, risk assessment, impact assessment, monitoring, improvement | The lifecycle, roles and quarterly review. Annex A on third-party relationships: [08](08-supplier-assurance.md). Annex A on operation and monitoring: [09](09-monitoring-fairness-and-drift.md). This pack is a starting point for such a system, not a certified one. |
| ISO/IEC 42005:2025 (AI system impact assessment) | Guidance on assessing an AI system's effects on people and society. Guidance, not a certification. | The worked [DPIA for UC-05](../register/dpia-uc05-onboarding-document-checks.md) covers the effects on people's data and rights. A full 42005 assessment would go wider. |
| ISO/IEC 27001:2022 and SOC 2 | Independent evidence of a supplier's information security. The transition from the 2013 edition of 27001 ended on 31 October 2025, so a 2013 certificate is no longer valid. A SOC 2 Type II report tests controls over a period, not at a point. | Question 7 in [08](08-supplier-assurance.md) |

## UK

| Source | Relevance | Where |
|---|---|---|
| UK GDPR: data protection impact assessments (Article 35) | Needed where processing is likely to result in a high risk to people. The ICO's sample template has seven steps. | [04](04-data-protection-screening.md), controls C06 and C12, and the worked [DPIA for UC-05](../register/dpia-uc05-onboarding-document-checks.md), which follows the ICO's steps |
| UK GDPR: automated decision-making (Articles 22A to 22D, in force from 5 February 2026) | Solely automated significant decisions are allowed with safeguards: information, the chance to make representations, human intervention and the ability to contest. Stricter where special category data is used. The ICO's final guidance (December 2026) says token or rubber-stamp review is not meaningful human involvement. | The second stop rule and the note under it in [02](02-scoring-model.md), control C16. The review health check in [09](09-monitoring-fairness-and-drift.md) and risks 1 and 3 in the UC-05 DPIA test whether a human check is real. |
| UK GDPR: processors and international transfers (Article 28, Chapter V as amended by the Data (Use and Access) Act 2025) | Written terms with every processor. Transfers out of the UK need adequacy regulations (including the UK Extension to the EU-US Data Privacy Framework) or safeguards such as the IDTA or the UK Addendum. The EU renewed its adequacy decision for the UK in December 2025, to 27 December 2031. | Questions 3 to 5 in [08](08-supplier-assurance.md) |
| UK GDPR: breach notification (Article 33) | Tell the ICO within 72 hours of becoming aware of a notifiable breach. Processors must tell the controller without undue delay. | Question 10 in [08](08-supplier-assurance.md), the breach row in [09](09-monitoring-fairness-and-drift.md) |
| Data Protection Act 2018, section 164A (from 19 June 2026) | Every controller must have a procedure for data protection complaints | Control C17, incidents in [09](09-monitoring-fairness-and-drift.md) |
| Money Laundering Regulations 2017 (amended by SI 2026/621) | Customer due diligence (regulations 27 and 28), record keeping (regulation 40), and a limit on using due diligence data for anything else (regulation 41) | Lawful basis, retention and function creep in the UC-05 DPIA |
| Equality Act 2010 | Indirect discrimination: a practice that puts a group at a particular disadvantage without a proportionate justification | Fairness in [09](09-monitoring-fairness-and-drift.md), control C14 |
| Financial Conduct Authority | No AI-specific rulebook, as I understand it. The FCA has said existing rules apply, including the Consumer Duty, senior manager accountability, outsourcing (SYSC 8) and operational resilience (SYSC 15A), where each applies to the firm. | The "regulated activity" question, controls C08 and C13, outsourcing in [08](08-supplier-assurance.md), vulnerable customers in [09](09-monitoring-fairness-and-drift.md) |

## EU

| Source | Relevance | Where |
|---|---|---|
| EU AI Act | Risk-based: some practices are banned, and "high-risk" systems (which include some uses in employment and access to essential services) carry heavy obligations. It can apply to a UK firm whose systems or outputs are used in the EU. The Digital Omnibus, adopted in 2026, moved the start date for most high-risk obligations to 2 December 2027 (2 August 2028 for AI built into regulated products). | The tiers are in the same spirit but are this firm's own. UC-08 (CV shortlisting) is the kind of use the Act treats as high-risk. |

## What this pack is not

It is an operating model for deciding and controlling use cases. It does not cover model development, supplier due diligence beyond the checklist in [08](08-supplier-assurance.md), or security testing of the platforms themselves. Those need their own processes.
