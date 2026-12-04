# From demo to deployment: running our agents in an agency's own cloud

*Tolga Erkal · December 3, 2026*

Our [agent demo](../demo.html) shows agents working on two sample services, SNAP applications and a REAL ID document pre-check. The question agencies ask next is a fair one: could we run this ourselves? We've now packaged the framework so an agency can run it in its own cloud account, with its own sign-in, connected to its own systems.

> **Reference build, not a live service.** Everything here has been tested on synthetic cases, with mock state systems and illustrative rules. It hasn't yet run in an agency's account or on real data. An agency would still do its own security review before using it.

## What an agency gets

One container with three parts:

- **An API for the agency's own portal.** Residents keep using the agency's website or app. The portal opens a case, passes on questions and documents, and shows the agents' replies. It only ever receives approved text. Flags, drafts and the audit trail stay with staff. The server also enforces the order of the steps, so a portal can't skip the checks.
- **A staff console.** This is where people decide. More on it below.
- **The agents.** The same six roles and safeguards as in the demo, set up for each service with a short service file.

We don't ship a public website. Every state has its own portal and design standards, and residents shouldn't have to learn a new one.

## The staff console: where a person decides

![The staff console showing a sample SNAP case: the application, the messages sent to the resident, and two flags, each quoting the line of the document it relies on, with buttons to mark the flag right or wrong](images/staff-console-case.jpg)

*A synthetic case in the sandbox. The orange banner shows it isn't real.*

Each case shows the application, what the resident has been sent, and every flag the agents raised, with the exact line of the document behind it highlighted. Staff mark each flag right or wrong, decide with reasons the resident will read, and send the notice. The agents' drafts are there too, labelled as suggestions.

The safeguards from our playbook are built into the console, not left to policy:

- **No decision without a named person and written reasons.** Agents have no way to decide.
- **Appeals go to someone else.** The person who made the decision can't review the appeal.
- **Only named supervisors can pause the agents.** When paused, every case goes straight to staff and residents get a plain message saying so.
- **Everything is logged.** Each staff action and each time someone opens an original document goes into a tamper-evident log.

The pages are plain HTML with no JavaScript, so they're quick to load and to pass an accessibility review. They passed an automated accessibility check (axe) on desktop and phone.

## Who can work which service

Staff sign in through the agency's own identity provider, such as Okta or Microsoft Entra ID. Each service lists who may work it, by person or by group. A DMV counter clerk sees REAL ID pre-checks; a SNAP caseworker sees SNAP cases; neither can open the other's. Once access is set, any service that isn't listed is closed to everyone, so adding a new service never opens it by accident.

## Photos and scans, checked by a person

Residents send photos of their documents, not typed text. The framework turns each photo or PDF into text, using Claude or Amazon Textract, and the agents check that text. Machine reading can be wrong, so the original is kept with the case and shown to staff beside the text, clearly marked as read by machine. Every flag quotes the text it relies on, so staff can compare the two.

## Connecting to the agency's systems

Agents reach state systems through the Model Context Protocol (MCP), an open standard for connecting AI to other software. Each connection is a small adapter that exposes only what the service needs. We provide:

- **Templates** for the common cases: a REST API, a database read through approved queries only, and systems that exchange files in batches.
- **A Salesforce adapter**, since many agencies run case work on Salesforce. It signs in as a dedicated integration user and exposes only the queries and updates the agency lists. Agents never write their own queries. Salesforce also offers its own MCP servers; we explain in the adapter guide when to use them instead.
- **A check every adapter must pass** before a service can use it. For example, a tool that can change records must never be labelled read-only, because read-only roles like Verify rely on that label.

## In the agency's own cloud

We wrote a deployment template for Amazon Web Services that works in AWS GovCloud. It sets up:

- the container on a private network, reachable only through the agency's load balancer;
- staff sign-in through the agency's identity provider, with the app checking the sign-in on every request;
- Claude through Amazon Bedrock, inside the agency's account;
- encrypted storage for cases;
- a write-once copy of every audit entry, locked so no one can change or delete it for the retention period (about seven years by default).

Claude is available through Amazon Bedrock in AWS GovCloud with FedRAMP High authorization, but the agency still does its own review and decides whether to approve the system. The container also runs on other clouds, with Claude through Anthropic's API or Google Cloud's Vertex AI.

## It checks itself before it starts

Each time it starts, the container checks the deployment before taking any cases:

- the Claude model answers in the agency's region;
- the audit copy really is locked;
- storage can be written;
- every connected system answers, with the right tools for each role;
- sign-in is set up.

If anything fails, it doesn't start, and the reason goes in the logs. A misconfiguration shows up as a failed deployment, not as a resident's problem.

## What it doesn't do yet

- **It runs as one container.** That's enough for a pilot handling thousands of cases a month, not a statewide rollout. Scaling out needs a shared database, which we'll design around a real agency's volumes.
- **Access is per service, not per case.** Anyone who works a service can open any of its cases. Assigning cases to particular people stays in the agency's own workflow.
- **Machine reading can be wrong.** That's why staff see the original. It doesn't remove the need to look.
- **It hasn't run in a real agency account yet.** The deployment template passes AWS's template checker (cfn-lint) for GovCloud and commercial regions, and the container is tested, but the first real deployment should be in a test account.

## Where this fits

This doesn't change how we work with agencies: we start with one service, the people who use and run it, and a pilot alongside the current process with full human review. What changes is that the pilot can run in the agency's own account from day one, on the same code that would go live.

If you have a service in mind, we can set up a sandbox with synthetic cases in your own account so your team can try the console before any real data is involved.
