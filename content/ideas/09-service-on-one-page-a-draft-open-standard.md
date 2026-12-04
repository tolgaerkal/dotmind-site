# Service on One Page: a draft open standard for public services that use AI agents

*Tolga Erkal · December 4, 2026*

Every vendor selling AI agents to government describes its safeguards in its own way. That leaves agencies comparing promises instead of comparing facts. We think public services need a shared way to say, in plain words and precisely enough for software to enforce: what each agent does, what it may touch, what it may tell residents, and where a person decides.

Today we're publishing a first draft of one, called Service on One Page, for anyone to read, use and comment on: [github.com/tolgaerkal/service-on-one-page](https://github.com/tolgaerkal/service-on-one-page).

> **A draft for comment.** Version 0.1 is based on three illustrative services and our own agent framework. It hasn't yet been used for a live service, and it will change with feedback. The examples are synthetic and aren't any agency's policy.

## Where it comes from

Our [open playbook](../playbook.html) asks agencies to fill in two templates before any agent goes live: "your service on one page" (what each agent role does, and where a person decides) and the guardrails sign-off (who owns it, what residents are told, how they challenge an outcome, who can pause it). Service on One Page turns those two templates into a file a computer can read.

## What a file says

A file is short enough for a program manager to review. Here's part of one, for a REAL ID document pre-check:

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

A file isn't valid if it leaves gaps that matter. If a role doesn't say where a person decides, the file fails: if you can't say, the design isn't ready. If the service sends messages in Spanish but doesn't tell Spanish speakers, in Spanish, that they're dealing with AI, it fails too.

## What a system must do with it

The file is only useful if software has to respect it. So the draft sets out 14 rules any system that runs a file must follow. In plain words:

- **People decide.** No agent can record a decision. A named person decides, with reasons the resident will read, and an appeal goes to someone else.
- **Agents only reach what they're given.** Roles that only check things can't be given tools that change records.
- **Every flag shows its evidence.** A flag must quote the document it relies on, and any amount of money must come from a calculation, not from the agent.
- **Residents only get approved messages.** They're told they're dealing with AI, in their language. Agents never tell anyone they don't qualify.
- **Someone can stop it.** One switch stops every agent at once, and the case goes to staff.
- **Everything is on the record.** Every agent action and every decision is logged in a way that shows if anything was changed later.

## How to check a vendor

Rules on paper are easy to claim. The draft comes with 17 test scenarios that a system runs to show it enforces them: an agent trying to approve a case itself, inventing a message, quoting something that isn't in the document, and so on. Each scenario says what must happen. A vendor writes a small adapter to run them against its own system.

Our own framework passes all 17. As a check on the tests themselves, we also ran them against a pretend system that says yes to everything: it failed every one.

## What we'd like from you

This is a first draft, and we've written it from three illustrative services. We'd like to hear from:

- **Agencies:** does it let you say what matters for your services? Which of your services wouldn't fit?
- **Vendors:** could your system run from it, and pass the scenarios?
- **Researchers and advocates:** what's missing to protect residents?

Open an issue on [GitHub](https://github.com/tolgaerkal/service-on-one-page) or email hello@dotmind.org. The specification is free to use under CC BY 4.0, and the schema, validator and tests under the Apache License 2.0.
