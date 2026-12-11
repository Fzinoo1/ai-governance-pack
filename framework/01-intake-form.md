# 1. Intake form

Anyone proposing an AI use case fills this in. It should take about 15 minutes. If it takes longer, the idea is not yet clear enough to assess.

The answers go into `register/use_cases.yaml`, one entry per use case, and the scoring in [02-scoring-model.md](02-scoring-model.md) is worked out from them.

## About the idea

| Question | Field |
|---|---|
| What is it called, in a few words? | `name` |
| Who in the business owns it and will answer for it? A role, not a team. | `owner` |
| What does it do, who uses it, and what happens to the output? Two sentences. | `description` |

## Value

| Question | Field | Answer |
|---|---|---|
| Roughly how many hours a month would it save, across everyone? | `hours_saved_per_month` | A number. Say how you estimated it. |
| How many people would use it or feel the benefit? | `people_affected` | A number |
| Does it improve quality or reduce a risk, beyond saving time? | `quality_benefit` | 0 none, 1 a little, 2 clearly, 3 strongly |

Hours saved is an estimate at this stage and usually an optimistic one. Treat it as a way to rank ideas, then measure it properly once something is live.

## Feasibility

Each is scored 1 to 3, where 3 is the easy end.

| Question | Field | 1 | 2 | 3 |
|---|---|---|---|---|
| Is the data it needs available, accurate and allowed to be used? | `data_ready` | No | Partly | Yes |
| How simple is it to build with tools we already have? | `simplicity` | New platform or integration needed | Some build work | Configuration only |
| How easy is the change for the people affected? | `ease_of_change` | Changes how a team works | Some new habits | Fits how they work now |

## Risk

These six answers decide the risk tier. Pick the option that is true of the design as proposed, not of a safer version you might build later.

| Question | Field | Options |
|---|---|---|
| Does it use data about identifiable people? | `personal_data` | `none`, `personal`, `special_category` (health, ethnicity, religion, biometrics and similar) |
| What part does it play in decisions about a person? | `decision_role` | `none`, `informs_human` (a person decides, using its output), `recommends` (it ranks or proposes an outcome), `decides` (no person involved) |
| Who sees the output? | `audience` | `internal`, `client_facing_reviewed` (a person checks it first), `client_facing_direct` |
| Is it part of a regulated activity? | `regulated_activity` | `true`, `false` |
| Can it act in other systems? | `autonomy` | `suggests`, `acts_with_approval`, `acts_alone` |
| Where is the data processed? | `data_location` | `tenant` (our own environment), `approved_vendor`, `unapproved` |

If you are unsure about an answer, pick the riskier option and say so. It is quicker to step a tier down after a conversation than to find out late that it should have been higher.
