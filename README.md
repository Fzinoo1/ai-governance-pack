# AI governance pack

An operating model for two questions every organisation adopting AI has to answer: **which use cases should we build, and what has to be true before each one goes live?**

It has a framework (nine short documents), scoring rules written as tested code, and a worked example: nine proposed use cases at a fictional wealth manager, scored, tiered and given their controls, with a completed data protection impact assessment for one of them.

![CI](https://github.com/Fzinoo1/ai-governance-pack/actions/workflows/ci.yml/badge.svg)

> **The worked example is invented.** "Harbour & Vane Wealth", its people and every number are made up. The legal notes were checked on 13 December 2026 and are not legal advice.

## The worked example

![Use cases plotted by value and feasibility, marked by risk tier](register/portfolio.svg)

| Decision | Use case | Risk tier | Why |
|---|---|---|---|
| Do now | UC-01 Staff policy and process assistant | Low | No personal data, internal, a person uses the answer |
| Do now | UC-02 Internal meeting notes and actions | Medium | Transcripts are personal data |
| Do now | UC-03 Compliance document first drafts | Medium | Personal data, regulated work, officer signs off |
| Do now | UC-04 Adviser email drafting | Medium | Reaches clients, but only after the adviser checks it |
| Pilot with full controls | UC-05 Onboarding document checks | High | Feeds a regulated decision about a person |
| Quick win | UC-09 Spreadsheet and formula helper | Low | Modest value, easy and safe |
| Prepare | UC-06 Client portal chatbot | High | High value, but answers clients with no human check and is hard to build |
| Backlog | UC-08 CV shortlisting | High | Ranks people, for little time saved |
| Do not proceed as designed | UC-07 Automatic onboarding decisions | Stop | Decides about a person with no human involved |

Full detail for each, with its required controls and risks, is in [`register/assessments.md`](register/assessments.md).

Three things the example is built to show:

- **Risk is not traded against value.** The client chatbot (UC-06) has the joint highest value score and is still high risk. One high-risk feature sets the tier, however useful the idea is.
- **A stopped idea is usually one redesign away from a permitted one.** Automatic onboarding decisions (UC-07) is stopped. The same process with an analyst making the decision (UC-05) goes ahead as a pilot. A test proves that changing only those two answers moves it from stop to high.
- **The most ordinary use case is not the lowest risk.** Meeting notes (UC-02) look harmless, but transcripts name people, so it is medium and needs a data protection screen. Most people guess low.

## What is in here

| Path | What it is |
|---|---|
| [`framework/01-intake-form.md`](framework/01-intake-form.md) | The 15-minute form: value, feasibility and six risk questions |
| [`framework/02-scoring-model.md`](framework/02-scoring-model.md) | Every scoring rule, the 13 risk rules and the decision table |
| [`framework/03-risk-tiers-and-controls.md`](framework/03-risk-tiers-and-controls.md) | 18 controls across three tiers, with the evidence each needs |
| [`framework/04-data-protection-screening.md`](framework/04-data-protection-screening.md) | Nine questions that decide whether a full impact assessment is needed |
| [`framework/05-lifecycle-and-decision-rights.md`](framework/05-lifecycle-and-decision-rights.md) | Five stages, who decides at each gate, and when to re-score |
| [`framework/06-acceptable-use-policy.md`](framework/06-acceptable-use-policy.md) | A one-page staff policy |
| [`framework/07-standards-and-law.md`](framework/07-standards-and-law.md) | How it maps to NIST AI RMF, ISO/IEC 42001, UK GDPR, the FCA and the EU AI Act |
| [`framework/08-supplier-assurance.md`](framework/08-supplier-assurance.md) | 12 questions for an AI model or service provider, the evidence for each, which answers block at each tier, and when to re-assess |
| [`framework/09-monitoring-fairness-and-drift.md`](framework/09-monitoring-fairness-and-drift.md) | What is watched once a use case is live, starting thresholds, who owns each check, and what sends it back to be re-scored |
| [`register/use_cases.yaml`](register/use_cases.yaml) | The nine intake forms |
| [`register/risk_register.csv`](register/risk_register.csv) | 12 risks, scored before and after controls, each with an owner |
| [`register/dpia-uc05-onboarding-document-checks.md`](register/dpia-uc05-onboarding-document-checks.md) | A completed DPIA for UC-05, following the ICO's seven steps |
| [`src/governance/score.py`](src/governance/score.py) | The rules as code |

## Why the rules are code

A governance process people cannot predict gets worked around. Here every rule is a line someone can read, and two people scoring the same form get the same answer. Changing a threshold is one edit, and the register, the chart and the tests all follow.

```bash
pip install -e ".[dev]"
python -m governance.build     # use_cases.yaml -> assessments, summary and chart
pytest -q                      # 65 tests
```

The tests check each risk rule on its own, the score bands at their edges, and that the documents, the code and the risk register agree: every control in the code appears word for word in the controls document, no risk leans on a control its use case is not required to have, every control, risk and use case id in any document exists, and the UC-05 DPIA carries the same tier, decision and risk scores as the register. CI rebuilds the register on every push and fails if the committed copy differs.

## One deliberate choice

UK law has allowed solely automated significant decisions, with safeguards, since February 2026. This framework stops them anyway. A firm starting out has not yet built those safeguards or shown they work, so the rule is stricter than the law on purpose, and the scoring document says who can relax it and when.

## Where this fits with my other work

- [kyc-compliance-agent-langgraph](https://github.com/Fzinoo1/kyc-compliance-agent-langgraph): controls C08 and C09 in practice. An agent that pauses for human approval and records the decision.
- [rag-eval-service](https://github.com/Fzinoo1/rag-eval-service): controls C07 and C14 in practice. An evaluation set with a pass mark, adversarial tests and a gate in CI.
- [ai-adoption-measurement](https://github.com/Fzinoo1/ai-adoption-measurement): what to measure once a use case is live.

## Limits

- Hours saved on the intake form are estimates, banded so a confident guess cannot dominate. Measure properly once something is live.
- The thresholds and tiers are a reasonable starting point for a regulated firm, not a standard. A different firm would set them differently.
- Suppliers are covered by a checklist ([08](framework/08-supplier-assurance.md)): what they keep, where, what evidence backs it, and when to look again. It is not full due diligence. Financial standing, contract negotiation and audit rights are for procurement and legal.
- The monitoring thresholds in [09](framework/09-monitoring-fairness-and-drift.md) are starting points to be replaced with figures from each pilot. The fairness screens are not legal tests.
- The DPIA is one worked example for one use case. A real one depends on the firm's own facts and its DPO.
- It does not cover model development or platform security testing.
