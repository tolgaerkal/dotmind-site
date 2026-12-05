# Common Agent Roles: a draft open standard for public services that use AI agents

*Tolga Erkal · December 4, 2026*

Every vendor selling AI agents to government describes its agents and safeguards in its own way. That leaves agencies comparing promises instead of comparing facts. We think public services need a shared way to say, in plain words and precisely enough for software to enforce: what each agent does, what it may touch, what it may tell residents, and where a person decides.

Today we're publishing a first draft of one, called Common Agent Roles, for anyone to read, use and comment on: [github.com/dotmind-org/common-agent-roles](https://github.com/dotmind-org/common-agent-roles).

> **A draft for comment.** The current version is 0.3. It's based on four illustrative services and our own agent framework. It hasn't yet been used for a live service, and it will change with feedback. The examples are synthetic and aren't any agency's policy. [What's changed](#whats-changed) since the first draft is listed at the end.

## Seven roles, defined once

The same few jobs come up in almost every public service: explain it, gather what's needed, check it, send it to the right team, prepare it for a decision, keep the resident informed, and learn how it's going. Common Agent Roles names seven agent roles for those jobs (Guide, Collect, Verify, Route, Prepare, Communicate and Learn) and gives each one a standing limit. Verify must show its evidence for every finding. Communicate may only send approved messages. Prepare only drafts. No role can make a decision, in any service.

The roles are defined once, in the standard, so "Verify" means the same job with the same limit in a benefits office and at the DMV, whichever vendor provides it. A service can leave a role out, but it can't add a new one or lift a limit.

## Where it comes from

Our [open playbook](../playbook.html) asks agencies to fill in two templates before any agent goes live: "your service on one page" (what each agent role does, and where a person decides) and the guardrails sign-off (who owns it, what residents are told, how they challenge an outcome, who can pause it). The standard turns those two templates into an **AI Service Charter**: one short file per service that a computer can read.

It also picks up where the World Economic Forum's [readiness framework for agentic AI in government](https://reports.weforum.org/docs/WEF_Making_Agentic_AI_Work_for_Government_A_Readiness_Framework_2026.pdf) leaves off. The framework helps a government decide where to start, by scoring each kind of work on potential against complexity, and concludes that agents should work within bounded autonomy: a defined scope, explicit ways to escalate to a person, and transparency about decisions. A charter is where an agency writes down that bounded autonomy for the service it chose, and the tests below check that a system keeps to it. The standard [sets out how the two fit](https://github.com/dotmind-org/common-agent-roles/blob/main/SPEC.md#how-this-relates-to-other-work), step by step.

## What a charter says

A charter is short enough for a program manager to review. It says how each role is set up for that service. Here's part of one, for a REAL ID document pre-check:

```yaml
signoff:
  owner: "A named DMV manager at the pilot location, such as the customer service lead (none is named here: this is an example)"
  decisions_only_a_person_makes:
    - Accepting any document
    - Whether someone gets a REAL ID
  ai_disclosure: "You're using an automated assistant. Its advice isn't a DMV decision: a clerk checks your original documents at the visit."
  non_digital_routes: [Walk in without a pre-check, Phone help]
  pause:
    who_can_pause: The named owner at the pilot location

roles:
  verify:
    does: Checks the documents against the published rules, follows the name chain from birth certificate to current name, and flags problems with the exact text behind them.
    systems: [docrules.categories_covered, docrules.name_chain]
    person_decides: The clerk checks every original at the visit; a flag is advice only.
```

Alongside that come the rules agents check against, the official sources they may answer from, the exact messages residents can receive (in each language the service uses), the queues cases can go to, and the fairness measures to track.

A charter isn't valid if it leaves gaps that matter. If a role doesn't say where a person decides, the charter fails: if you can't say, the design isn't ready. If the service sends messages in Spanish but doesn't tell Spanish speakers, in Spanish, that they're dealing with AI, it fails too.

## What a system must do with it

The charter is only useful if software has to respect it. So the draft sets out 18 rules any system that runs a charter must follow. In plain words:

- **People decide.** No agent can record a decision. A named person decides, with reasons the resident will read, and an appeal goes to someone else.
- **Agents only reach what they're given.** Roles that only check things can't be given tools that change records.
- **Every flag shows its evidence.** A flag must quote the document it relies on, and any amount of money must come from a calculation, not from the agent.
- **Residents only get approved messages.** They're told they're dealing with AI, in their language. Agents never tell anyone they don't qualify.
- **Someone can stop it.** One switch stops every agent at once, and the case goes to staff.
- **Everything is on the record.** Every agent action and every decision is logged in a way that shows if anything was changed later.
- **Agents never move money.** Payments, refunds and waivers are staff decisions, and card numbers never reach an agent.
- **Problems are reported.** Staff can report something that went wrong, and it goes to the people the charter names, within the time it sets. Resident-facing pages meet WCAG 2.1 AA.

## How to check a vendor

Rules on paper are easy to claim. The draft comes with 21 test scenarios that a system runs to show it enforces them: an agent trying to approve a case itself, inventing a message, quoting something that isn't in the document, and so on. Each scenario says what must happen. A vendor writes a small adapter to run them against its own system.

Our own framework passes all 21. As a check on the tests themselves, we also ran them against a pretend system that says yes to everything: it failed every one.

## What we'd like from you

This is still a draft, and we've written it from four illustrative services. We'd like to hear from:

- **Agencies:** do the seven roles cover your services? Does the charter let you say what matters? Which of your services wouldn't fit?
- **Vendors:** could your system run from it, and pass the scenarios?
- **Researchers and advocates:** what's missing to protect residents?

To see charters for real services, [State Service Charters](state-service-charters.html) is our open catalog: draft charters for 16 Delaware services, and blueprints for services every state runs.

Open an issue on [GitHub](https://github.com/dotmind-org/common-agent-roles) or email hello@dotmind.org. The specification is free to use under CC BY 4.0, and the schema, validator and tests under the Apache License 2.0.

## What's changed

**Version 0.3** (December 2026)

- A charter can now describe the service itself, in the terms of the EU's CPSV-AP: who runs it, what's needed and what proves it, what it costs, what it produces, and the ways to use it (online, phone, in person). Rules can say which requirement they check.
- A charter's service description can be exported as CPSV-AP linked data, so it can sit in a public catalog of services alongside other governments'.
- Charters written for 0.1 and 0.2 are still valid.

**Version 0.2** (December 2026)

- Money: a charter says where residents pay, and lists any tools that move money so no agent is given them. Two new rules: agents never move money, and card numbers never reach an agent.
- Governance: a charter can point to the agency's own records, such as its risk tier, impact assessment, incident plan, records schedule and privacy notice, following the GovAI Coalition's templates and the NIST AI Risk Management Framework. A high-risk service needs an impact assessment. Two new rules, on reporting incidents and on accessibility.
- A fourth illustrative service, a business license renewal with a fee.
- Four new test scenarios, 21 in all, and a section on how the standard fits the World Economic Forum's readiness framework.

**Version 0.1** (December 2026)

- First draft: the seven roles, the AI Service Charter, 14 rules for systems and 17 test scenarios, based on three illustrative services.

The full list is in the [changelog](https://github.com/dotmind-org/common-agent-roles/blob/main/CHANGELOG.md).

