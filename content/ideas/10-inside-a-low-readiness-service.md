# Inside a low-readiness service: our studies against the WEF readiness framework

*Tolga Erkal · December 4, 2026*

The World Economic Forum's [readiness framework for agentic AI in government](https://reports.weforum.org/docs/WEF_Making_Agentic_AI_Work_for_Government_A_Readiness_Framework_2026.pdf) (April 2026, with Capgemini) is the most useful map we've seen of where AI agents fit in government. It scores 70 recurring government functions on potential against complexity and sorts them into high, medium and low readiness. Our [playbook](../playbook.html) uses a simpler version of the same score.

The framework rates "eligibility assessment and verification" as low readiness, one of the least ready functions for agents. Yet one of our two studies is a SNAP application, which is an eligibility service. So we checked our studies against the framework, function by function.

> **Illustrative studies.** Both are studio studies, not live projects. The scores below are the framework's global estimates, calculated from its published tables; a state would adjust them to its own conditions.

## A service isn't a function

The framework's unit is the function: a recurring workflow, such as document processing, that shows up across many agencies. A service that residents use, like applying for SNAP, is made of several functions. Some of them are ready for agents and some aren't.

Here are the functions inside our two studies, with the framework's readiness score (potential minus complexity) and the agent role that does the work:

| Function (WEF) | Readiness | Score | SNAP | REAL ID |
| --- | --- | --- | --- | --- |
| Public information and guidance provision | High | 2.17 | Guide explains SNAP and runs the screening | Guide works out which documents apply |
| Service appointment and queue management | High | 2.00 | Prepare offers interview times that fit her shifts | Communicate sends reminders and locations |
| Document validation and processing | High | 1.67 | Verify matches pay stubs and leases to the form | Verify checks each photo against the published rules |
| Case tracking and orchestration | Medium | 1.50 | Route puts urgent cases first | |
| Benefit calculation and distribution | Medium | 1.50 | Staff, with amounts from calculation tools | |
| Application intake and initial processing | Medium | 1.00 | Collect builds the checklist and gathers documents | Collect builds the checklist |
| Identity verification and authentication | Medium | 1.00 | | The clerk checks the originals at the counter |
| Multilingual content adaptation | Low | 0.50 | Messages translated and approved in advance | |
| Eligibility assessment and verification | Low | −0.17 | A caseworker decides | |

Read down the right-hand columns and a pattern shows. Agents work in the high and medium rows. In the low rows, a person does the work or signs it off in advance.

## What this means for SNAP

The framework's advice is to start with functions that present, aggregate or monitor information before ones where agents would influence sensitive decisions. Inside one service, that's the line our agent roles already draw:

- **Agents do the information work.** Guide, Collect, Verify, Route and Prepare explain, gather, check, sort and summarize. Those are mostly high and medium-readiness functions.
- **A caseworker makes the eligibility decision.** No agent can record one. The agents' job is to hand over a case that's complete, with evidence linked to every flag.
- **Amounts come from calculations, not from the agent.** The framework rates benefit calculation as medium readiness. We're more cautious: any amount an agent puts in a draft has to come from a calculation tool or a document, and staff confirm it.
- **Translation is done in advance.** The framework rates multilingual content adaptation as low readiness. Notices and status messages are written and approved in each language before the service starts. Agents fill in the blanks; they don't translate them on the fly.

So a low-readiness service can still be a good place for agents, as long as they stay in the parts that are ready and a person keeps the rest. That's why our playbook scores SNAP as readiness 1, not 0: worth doing, but only with agents kept to gathering, checking and preparing.

## What this means for REAL ID

The REAL ID pre-check sits almost entirely in high-readiness functions: public guidance, document validation and appointments. Its one medium row, identity verification, stays with the clerk, who checks the originals at the counter. The agent's advice is never a decision. That's why it's a good first service: the framework and our playbook both point the same way.

## Try it on your own services

1. **Break the service into functions.** Use the framework's list of 70 as a checklist.
2. **Look up each function's readiness.** Then adjust for your state: your data, your systems, your rules.
3. **Give agents the high and medium rows,** with the limits of their role.
4. **Keep the low rows with people,** or have people sign off the content in advance, as with translated messages.
5. **Write it down.** An [AI Service Charter](common-agent-roles-a-draft-open-standard.html) records which role does what and where a person decides, so it can be reviewed, tested and reused.

If you'd like help breaking down one of your services, [bring it to us](https://dotmind.org/#contact).

## Sources

- World Economic Forum and Capgemini, *[Making Agentic AI Work for Government: A Readiness Framework](https://reports.weforum.org/docs/WEF_Making_Agentic_AI_Work_for_Government_A_Readiness_Framework_2026.pdf)* (April 2026). Scores calculated from Table 2 using the report's method.
- Our studies: [SNAP applications](../studies/delaware-snap.html) and [the REAL ID pre-check](../studies/delaware-dmv-real-id.html).
