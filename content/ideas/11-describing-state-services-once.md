# Describing state services once: what states can learn from Europe's CPSV-AP

*Tolga Erkal · December 5, 2026*

Every state publishes its services: on agency websites, in a services directory, in PDFs and phone scripts. But almost no state describes them in a form a machine can read reliably. Who runs the service? What do you need to bring? What does it cost? Which law sets the rules? Can you do it by phone? A resident has to piece that together, and so does any AI agent that's meant to help them.

Europe has spent more than ten years on this problem. Its answer is a shared way to describe a public service, the Core Public Service Vocabulary Application Profile, or CPSV-AP. We think states should borrow it, adapt it, and start with a few services, not wait for a national standard.

> **Our own work is illustrative.** The Delaware inventory and draft descriptions below were made by dotmind from public pages. They haven't been reviewed by the State or its agencies.

## What CPSV-AP is

CPSV-AP is a data model for describing public services, maintained by the European Commission's SEMIC programme. We used version 3.2.0. It describes a service in a fixed set of parts:

- **Who's responsible:** the competent authority.
- **What's needed:** the requirements, and the evidence that meets each one.
- **What you get:** the output, such as a license or a certificate.
- **What it costs,** and **the channels:** online, phone, in person, mail.
- **The law behind it,** and the **life or business events** it belongs to, such as having a baby or starting a business.

Descriptions are published as linked data, and a set of published checks, called SHACL shapes, tells you whether a description is complete and well formed. The Commission also offers free tools to create, edit and validate descriptions, and to map them to other models.

It's used, not just published. Flanders built its own model for local governments on it. Estonia uses it to gather service descriptions from across government. Italy has its own national version. Each kept the core and added what its own system needed. That's the model for a US state.

## Why the state level

Most services residents use are run by states, or by counties under state rules. Even federal programs such as SNAP and unemployment insurance are delivered by states, under state law, with state forms and state offices. So the facts that matter to a resident (where to go, what to bring, what it costs, who decides) live at the state level.

States also already have the raw material. Many have a central services directory. Delaware's Go DE directory lists 131 services, each tagged with an agency, an audience, a category and a life event. That's most of a CPSV-AP description already, just not in a shared format.

And there's a precedent. Federal data catalogs use DCAT-US, the US version of DCAT, a W3C vocabulary for describing datasets that Europe also builds its data portals on. Describing services is the next step, and a state can take it without waiting for anyone.

## What a state version needs

CPSV-AP was written for EU member states. A state version would keep the core and add a few things:

- **Who runs it, and who sets the rules.** Many services are delivered locally under state rules, or by the state under federal rules. A description should say both.
- **Eligibility.** In the US, the hard part is usually who qualifies: income limits, household size, residency, age. CPSV-AP's requirements and rules can carry this, but a state version should make it central.
- **State law.** Each service should point to the section of the state code or administrative code that governs it.
- **Languages.** Which languages the service and its forms are available in, to match the state's language access rules.
- **Where to get help.** 211, navigators and community organizations that help people use the service, alongside the agency's own channels.
- **Readiness for AI agents.** Whether the description is good enough for an agent to answer from, and who signed it off.

## What we tried in Delaware

To see how far a state can get from what's already public, we built an inventory of Delaware's services from the Go DE directory and the State's list of online services: 318 services in all, each with an agency, a link and a guess at the kind of interaction. 129 are payments, and 61 of those are school payment pages, one per school or district: one pattern, described once.

We exported the whole inventory as CPSV-AP linked data, and it passes the European checks. Then we wrote fuller descriptions for 16 commonly used services, from eleven offices: unemployment claims, the housing waiting list, a birth certificate, fishing licenses, boat and vehicle registration, public records requests, a child care complaint, a work injury report, a state park booking and more. Each says who runs it, what's needed, what it costs, how to reach a person and which law applies. Each one passes the same checks. They're all now published openly, with blueprints other states can start from, in [State Service Charters](state-service-charters.html).

What we learned:

- **The descriptions are the hard part, not the format.** Fees were missing from some official pages. One service had no single phone number. The rules for registering a boat take a long paragraph to explain.
- **Writing them down shows where residents will struggle.** When we ran simulated residents through each service, the ones with the longest rules had the most people give up.
- **The same description serves people and agents.** Our open standard for public-service AI agents, [Common Agent Roles](common-agent-roles-a-draft-open-standard.html), now uses CPSV-AP's terms for a service's facts. An agent answers from the description, and a person signs it off.

## Where a state could start

1. **Pick 20 services** that residents use most, from different agencies.
2. **Describe each one** in CPSV-AP's terms, with the agency that runs it checking every fact.
3. **Publish the descriptions** as open data, next to the pages residents already use.
4. **Check them** with the European tools, and keep them current as fees and rules change.
5. **Use them everywhere:** the state portal, search engines, 211, and any AI assistant the state approves.

A few states doing this the same way would give the country a common shape for state services, built from the ground up. To save starting from scratch, our [open catalog](state-service-charters.html) has blueprints for five services every state runs. We'd be glad to help a state try it with its first services: [get in touch](https://dotmind.org/#contact).

## Sources

- European Commission, SEMIC, [Core Public Service Vocabulary Application Profile 3.2.0](https://semiceu.github.io/CPSV-AP/releases/3.2.0) and [its uses by member states](https://interoperable-europe.ec.europa.eu/node/720038/about).
- European Commission, [Catalogue of Services tools](https://ec.europa.eu/isa2/solutions/core-public-service-vocabulary-application-profile-cpsv-ap_en).
- Data.gov, [DCAT-US 3.0](https://resources.data.gov/standards/catalog/dcat-us-3/quality-governance/).
- State of Delaware, [Go DE services directory](https://go.delaware.gov/services-directory/search?query=all) and [online services](https://delaware.gov/guides/online-services/).
- Our open catalog of drafts and blueprints: [State Service Charters](https://github.com/dotmind-org/state-service-charters).
- How Common Agent Roles maps to CPSV-AP: [the standard's specification](https://github.com/dotmind-org/common-agent-roles/blob/main/SPEC.md).
