# Request to AI map

The numbers come from `scripts/size_requests.py`.

| Request type | Baseline hours per month | Baseline minutes per request | Risk | Recommendation | Reason |
| --- | ---: | ---: | --- | --- | --- |
| Payroll questions | 25.00 | 15 | medium | AI drafts, human approves | AI can prepare a draft and a person can check it. |
| Benefits questions | 21.67 | 10 | low | AI drafts, human approves | AI can prepare a draft and a person can check it. |
| Employment certificates | 20.00 | 8 | low | AI end to end | Clear rules, low risk, and enough work to justify setup. |
| Leave balance questions | 20.00 | 5 | low | move to self-service | Requesters can complete this low-risk task directly. |
| Contract changes | 20.00 | 40 | high | keep with people | A mistake would have serious consequences. |
| Onboarding checklists | 18.00 | 12 | low | AI drafts, human approves | The rules are clear, but the workload is below the minimum for full automation. |
| Workplace accommodation requests | 12.83 | 55 | high | keep with people | A mistake would have serious consequences. |
| Address changes | 12.00 | 4 | low | move to self-service | Requesters can complete this low-risk task directly. |
| Visa letters | 10.00 | 30 | high | keep with people | A mistake would have serious consequences. |
| Policy acknowledgements | 7.50 | 5 | low | move to self-service | Requesters can complete this low-risk task directly. |
| Corrections to personal records | 5.60 | 12 | medium | AI drafts, human approves | AI can prepare a draft and a person can check it. |
| Role and team directory questions | 5.33 | 5 | low | move to self-service | Requesters can complete this low-risk task directly. |

## Roadmap

### First version

Start with the largest low-risk workloads that have a change to pilot.

- Benefits questions - AI drafts, human approves
- Employment certificates - AI end to end
- Leave balance questions - move to self-service

### Later changes

- Payroll questions - AI drafts, human approves
- Onboarding checklists - AI drafts, human approves
- Address changes - move to self-service
- Policy acknowledgements - move to self-service
- Corrections to personal records - AI drafts, human approves
- Role and team directory questions - move to self-service

### No change planned

- Contract changes
- Workplace accommodation requests
- Visa letters

## What to track

For each request type, use the table as the before baseline. After any change,
measure average staff handling minutes per request and total staff hours per month.
Include staff time spent reviewing drafts and handling exceptions. Compare both
measures with the baseline and record monthly volume so changes in demand are visible.
