# 5. Lifecycle and decision rights

Five stages. Each has one gate and one person or group who decides. What is watched from the pilot onwards, and by whom, is in [09](09-monitoring-fairness-and-drift.md). Suppliers are checked against [08](08-supplier-assurance.md) before they are approved.

| Stage | What happens | Gate to pass | Who decides |
|---|---|---|---|
| 1. Propose | Owner fills in the intake form | Form complete | AI lead |
| 2. Assess | Scored and tiered. Screening and DPIA if required. | Decision recorded in the register | Low and medium: AI lead. High: governance forum. |
| 3. Pilot | Built and tested with a small group. Evaluation set run. | Pass mark met, controls evidenced | Owner and AI lead. High: plus compliance and the accountable senior manager. |
| 4. Live | Rolled out with guidance and training. Adoption and quality measured. | None. Monitoring runs. | Owner |
| 5. Review | Quarterly check of quality, incidents, use and whether the tier is still right | Continue, change or retire | Owner and AI lead. High: governance forum. |

## Roles

| Role | Responsible for |
|---|---|
| Business owner | The outcome. Answers for the use case, its risks and its benefits. Always a named role in the business, never the technology team. |
| AI lead | Running the pipeline, the register and the scoring. Approves low and medium use cases. |
| Data protection officer | Screening and DPIAs. Can stop any use case on data protection grounds. |
| Compliance | Regulatory view. Signs off high-tier use cases. |
| Accountable senior manager | Final sign-off for high-tier use cases in their area. |
| Governance forum | Meets monthly. Decides high-tier use cases, reviews the register, changes the rules. |

## When a use case moves tier

A use case is re-scored whenever its answers to the six risk questions change. Typical triggers:

- It starts using a new data source
- Its output starts going to clients, or the human check is removed
- It is given the ability to act in another system
- The model or vendor changes

Moving up a tier means meeting the extra controls before the change goes live, not after.

## Retiring a use case

Recorded in the register with the date and reason. Access is removed, and logs are kept for the retention period the DPO has set.
