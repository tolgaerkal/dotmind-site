# Agents are coming to government. Here's what has to come with them.

*Tolga Erkal · December 5, 2026*

In a TED talk this year, Swami Sivasubramanian, who leads agentic AI at Amazon Web Services, gave one of the clearest explanations of AI agents we've heard. It's worth twenty minutes of anyone's time. It also explains, almost point by point, why dotmind exists.

## Agents act; chatbots answer

His example is a scientist who wants to explore a new protein. Ask a chatbot and you get a list of six experiments to try. That's where its help ends. Give the same goal to an agent and it plans the work, writes the code, runs the experiments with the tools it has, pulls the results together, notices what failed and tries again. A week of work becomes hours.

Now put a resident in that scientist's place. She works shifts, has two children, and needs food assistance. A chatbot on a state website can tell her which documents SNAP asks for. An agent could do much more: work out which documents apply to her, check that the pay stub she photographed is the right one, notice that her lease is missing a page, offer interview times that fit around her shifts, and prepare her case so a caseworker can decide it in one sitting rather than three.

That's the shift. Agents don't just explain government; they can do the work of it. And that's exactly why they need more than a good model.

## What has to happen first

Sivasubramanian names three things agents need before we can trust them and make them part of daily life. They need to be easy to build; they need to earn trust, because people expect near-perfection even for simple tasks; and anyone, not only programmers, needs to be able to build them.

His answer to the trust problem is striking. His team wrote the rules for the software their agent uses as precise logic, and every action the agent proposes is checked against those rules before it runs. If the check fails, the agent is told why and tries again, without anyone stepping in. The rules don't live in the agent's instructions, where a model might ignore them. They live in code, where it can't.

We think that's the right instinct, and public services need it most of all. But in government, trust means more than getting the software right.

## Trust in government means more than accuracy

When a company's agent makes a mistake, a customer is annoyed. When a government agent makes a mistake about food, housing or unemployment benefits, a family can go without. That's why public benefits come with rights that no technology changes: a decision made by a person, written reasons, notice, and a fair hearing if you disagree.

So for public services, "can we trust the agent?" breaks into five questions:

- **Who decides?** Agents can gather, check, prepare and explain. A person decides, with reasons, and appeals go to someone else. No agent should ever be able to decide, however good it gets.
- **Can you show the work?** Months later, an agency must be able to prove what was decided, on what evidence, and by whom.
- **Is it fair?** An agent that works well in English and badly in Spanish, or well for office workers and badly for shift workers, isn't good enough. Unevenness has to be measured, not assumed away.
- **Who's in control?** The agency decides what agents can see and do, which messages reach residents, and when to switch them off.
- **Does it work for everyone?** Phone, mail and in-person help stay. No one has to use an agent.

Sivasubramanian says the role of people changes: from doing every step to steering the agents and reviewing their work, the way you'd review a colleague's. In a benefits office, that person is the caseworker. Agents should give caseworkers their time back for judgement, not take judgement away from them.

## Better models make this matter more, not less

It's tempting to think these questions will fade as models improve. We think the opposite. As models get better, agents get cheaper, and they'll be trusted with more. The step-by-step prompts and workarounds we write today will matter less. What won't go away is the need for a person to decide, for the work to be shown, for fairness to be measured, and for the agency to stay in control. More capable agents call for clearer boundaries, not looser ones.

So that's what we build on. dotmind is a studio for state governments, and everything we make is meant to outlast any particular model:

- **[Common Agent Roles](common-agent-roles-a-draft-open-standard.html),** a draft open standard. It defines seven jobs agents do in almost every public service (guide, collect, verify, route, prepare, communicate, learn), each with limits that don't change. A one-page charter for each service says what the agents do and where a person decides, and published tests check that a system keeps the rules, whichever company built it.
- **Services described once, in a shared format.** Agents can only be as good as what they know about a service. We've described [Delaware's services](describing-state-services-once.html) in the European format for public services, and published [open blueprints](state-service-charters.html) that other states can start from.
- **Practice before people.** Sivasubramanian says agents need simulated worlds to practise in before they meet real conditions. Our service simulator runs a service past many simulated residents, who differ in age, language and circumstances, before a single real person uses it, and it shows where they get stuck.
- **An agent framework an agency runs itself,** in its own cloud, with a staff console where people make every decision and every agent action on the record.

## Why now

Platforms will soon offer "human in the loop" and "guardrails" as product features. That's welcome. But a checkbox in a vendor's product isn't the same as a state being able to say, in writing and in public, what its agents may do, who decides, and how it knows the agents are fair. That needs a shared method that belongs to no single company. It's why we publish our work openly.

Sivasubramanian ends with his own story: growing up in rural India with about ten minutes a week on a shared school computer, which taught him to make every minute count. His closing promise to the audience is: "Your 10 minutes are coming."

For many residents, ten minutes is all they have: a break between shifts, a wait at the bus stop, the time before the children wake up. That's when people apply for help, renew a licence or find out where their refund is. Agents could make those ten minutes enough. Our job is to make sure that when they do, a person still decides, the work is shown, and everyone is served fairly.

If you work in a state agency and want to try this with one of your services, [talk to us](https://dotmind.org/#contact).

## Sources

- Swami Sivasubramanian, *[Everything you need to know about AI agents](https://www.ted.com/talks/swami_sivasubramanian_everything_you_need_to_know_about_ai_agents)*, TEDAI Vienna, September 2025.
- Our draft open standard: [Common Agent Roles](https://github.com/dotmind-org/common-agent-roles).
- Our open catalog of service descriptions: [State Service Charters](https://github.com/dotmind-org/state-service-charters).
