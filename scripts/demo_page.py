"""demo.html: a readable walkthrough of one recorded run of the dotmind-agents framework.

The data comes from dotmind-agents (examples/snap/export_demo.py) and lives in
content/demo/demo-data.json. The page is static: no scripts, just the process,
step by step, with what the resident saw, what the agents did and the safeguard
at work.
"""
from __future__ import annotations

import html
import json
from datetime import datetime
from pathlib import Path

e = html.escape
DISPLAY = "font-family: Space Grotesk, Inter, sans-serif"

KIND = {"pay_stub": "pay stub", "lease": "lease", "photo_id": "photo ID", "utility_bill": "utility bill"}
SAFETY_NET = {
    "limited_access": "Limited access", "evidence": "Evidence on every flag", "no_denials": "Never says someone doesn't qualify",
    "official_sources": "Official sources only", "calculations": "Amounts come from calculations",
    "approved_messages": "Approved messages only", "routing": "Only the service's queues",
}
STEP_INTRO = {
    "ask": ("Ask", "Guide", "Answers must cite the official guide, and can never say someone doesn't qualify."),
    "provide": ("Provide", "Collect", "Collect can explain how to fix a file, but it can't refuse anything."),
    "check": ("Check", "Verify and Route", "A flag is accepted only if its quote is really on the page. State systems are read-only for Verify."),
    "prepare": ("Decide", "Prepare, then a caseworker", "No agent has a tool to decide. Drafts wait for a person."),
    "follow_up": ("Follow up", "Communicate", "Agents can only send approved messages. Decision notices come from staff."),
}
# An example of what a caseworker might decide for the first household (written for this page)
EXAMPLE_DECISION = {
    "outcome": "more information needed",
    "reasons": "Your pay stubs cover 14 of the last 30 days, and your lease shows a different address",
}

CSS = """
.wt h2{font-family:Space Grotesk,Inter,sans-serif;font-weight:600;font-size:clamp(24px,3vw,30px);letter-spacing:-.01em;margin:0;line-height:1.2}
.wt h3{font-family:Space Grotesk,Inter,sans-serif;font-weight:600;font-size:18px;margin:0}
.wt p{margin:0}
.wt .note{background:#FFF1E8;border-left:4px solid #C2410C;border-radius:8px;padding:12px 16px;font-size:16px;color:#3F3D38}
.wt .step{display:flex;flex-direction:column;gap:16px;padding-top:28px;border-top:1px solid #E2E0D8}
.wt .num{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:50%;background:#121417;color:#fff;font-weight:600;font-size:16px;margin-right:10px;vertical-align:2px}
.wt .who{font-size:15px;color:#57554F;margin-top:4px}
.wt .lede{font-size:18px}
.wt .cols{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:start}
@media (max-width:760px){.wt .cols{grid-template-columns:minmax(0,1fr)}}
.wt .card{background:#fff;border:1px solid #E2E0D8;border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:10px}
.wt .label{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#57554F}
.wt .msg{border-radius:12px;padding:10px 12px;font-size:15px;line-height:1.45;white-space:pre-line}
.wt .msg b{display:block;font-size:12px;color:#57554F;margin-bottom:2px}
.wt .msg.res{background:#121417;color:#fff}.wt .msg.res b{color:#CFCCC3}
.wt .msg.agent{background:#F1EFE9}
.wt .msg.staff{background:#FFF1E8;border:1px solid #FDBA8C}
.wt ul.did{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:6px;font-size:15px}
.wt .sys{font-size:12px;font-weight:600;color:#1E3A8A;background:#EAF2FF;border-radius:4px;padding:1px 6px;white-space:nowrap}
.wt .chk{color:#14532D;font-weight:600}
.wt .guard{font-size:15px;color:#3F3D38;border-left:3px solid #C2410C;padding-left:12px}
.wt .flag{border:1px solid #E2E0D8;border-left:4px solid #C2410C;border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;font-size:15px}
.wt .doc{font-family:ui-monospace,Menlo,monospace;font-size:13px;background:#FBFAF7;border:1px solid #E2E0D8;border-radius:8px;padding:10px 12px;white-space:pre-wrap;margin:0;overflow-wrap:anywhere}
.wt mark{background:#FDBA8C;border-radius:2px;padding:0 2px}
.wt .draft{white-space:pre-wrap;font-family:inherit;font-size:15px;background:#FBFAF7;border:1px solid #E2E0D8;border-radius:10px;padding:12px;margin:0}
.wt .person{border:2px solid #C2410C;background:#FFFBF8}
.wt table{border-collapse:collapse;width:100%;font-size:15px;background:#fff;border:1px solid #E2E0D8;border-radius:12px;overflow:hidden}
.wt th,.wt td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid #E2E0D8}
.wt tbody th{font-size:15px;color:#121417;background:#fff;width:22%}
.wt th{font-size:13px;color:#57554F;font-weight:600;background:#FBFAF7}
.wt .no{color:#8A1C13;font-weight:600}
.wt code{font-size:13px;background:#F2F1EC;border-radius:4px;padding:1px 5px;overflow-wrap:anywhere}
@media (max-width:760px){.wt table,.wt thead,.wt tbody,.wt tr,.wt th,.wt td{display:block}.wt thead{display:none}
.wt tr{border-bottom:1px solid #E2E0D8;padding:10px 12px}.wt tbody th{width:auto;padding:0 0 2px;border:0;font-size:16px}.wt tbody th::before{display:none}.wt td{border:0;padding:2px 0}.wt td::before{content:attr(data-h);display:block;font-size:12px;font-weight:600;color:#57554F;text-transform:uppercase;letter-spacing:.04em;margin-top:6px}}
"""


def _first(name: str) -> str:
    return name.split(" ")[0]


def _kind(h, doc_id) -> str:
    doc = next((d for d in h["documents"] if d["id"] == doc_id), None)
    return KIND.get(doc["kind"], doc["kind"]) if doc else "file"


def _did(step, h, service) -> list[str]:
    """What the agents did in a step, in plain words, from the audit log."""
    name = _first(h["resident"]["name"])
    out = []
    for ev in step["events"]:
        a = ev.get("arguments", {})
        role = ev["actor"].title()
        if ev["event"] == "route":
            q = service["queues"].get(ev.get("queue"), ev.get("queue"))
            out.append(f"<b>Route</b> sent the case to <b>{e(q.lower())}</b>.")
            continue
        if ev["event"] == "refused":
            out.append(f"<span class='no'>Refused:</span> {e(ev.get('reason', ''))}")
            continue
        if ev["event"] != "tool_call":
            continue
        t = ev["tool"]
        sys = "<span class='sys'>state system</span> "
        text = {
            "answer_resident": f"answered {name} from the official guide. <span class='chk'>Checked:</span> cites the guide; no “you don't qualify”.",
            "build_checklist": f"built {name}'s checklist of what to provide.",
            "mark_collected": "marked the files collected. Missing items can still follow.",
            "note_file_problem": f"explained what was wrong with the {e(_kind(h, a.get('document_id', '')))} and how to fix it. Nothing was refused.",
            "record_finding": f"flagged: {e(a.get('summary', ''))} <span class='chk'>Checked:</span> the quote is on the page.",
            "write_draft": f"wrote a draft {e(str(a.get('kind', '')).replace('_', ' '))} for the caseworker. <span class='chk'>Checked:</span> every amount comes from a calculation, the application or a document.",
            "send_message": f"sent the approved message <code>{e(a.get('template_id', ''))}</code>.",
            "records__verify_identity": f"{sys}checked {name}'s name and date of birth with identity records (read-only).",
            "rules__calculate_days_covered": f"{sys}asked the rules engine how many days the pay stubs cover.",
            "rules__calculate_monthly_income": f"{sys}asked the rules engine to calculate monthly income.",
            "rules__expedited_screen": f"{sys}asked the rules engine whether the household may need 7-day service.",
            "scheduling__offer_interview_times": f"{sys}got interview times from the scheduling system.",
        }.get(t)
        if t == "route_case" or text is None:
            continue
        out.append(f"<b>{role}</b> {text}")
    return out


def _summary(step, h, service) -> list[str]:
    n = _first(h["resident"]["name"])
    k = step["key"]
    if k == "ask":
        return [f"{n} asks how to apply. Guide answers from the official guide, says it's automated, and builds a checklist."]
    if k == "provide":
        return [f"{n}'s {len(h['documents'])} documents arrive: " + ", ".join(sorted({KIND.get(d['kind'], d['kind']) + 's' if sum(x['kind'] == d['kind'] for x in h['documents']) > 1 else KIND.get(d['kind'], d['kind']) for d in h['documents']})) + ".",
                "Collect checks each one as it arrives. " + ("It can't read one, so it explains how to take a better photo. Nothing is refused."
                                                            if step["to_resident"] else "All of them can be read.")]
    if k == "check":
        f = step["findings"]
        q = service["queues"].get(step["queue"], step["queue"]).lower()
        return ["Verify checks the ID against state records and counts the days the pay stubs cover.",
                (f"It finds {len(f)} problem{'s' if len(f) > 1 else ''} and flags each one with the exact text from the document."
                 if f else "Everything matches, so it raises no flags."),
                f"Route screens for 7-day service and sends the case to {q}."]
    if k == "prepare":
        return ["Prepare writes a case summary and a draft request for the missing items. Then the agents stop.",
                f"Nothing reaches {n} until a caseworker decides."]
    return [f"Communicate sends {len(step['to_resident'])} approved messages: the receipt, interview times and what's still missing.",
            "The decision notice comes from the caseworker, not an agent."]


def _doc_excerpt(h, ev) -> str:
    doc = next((d for d in h["documents"] if d["id"] == ev["document_id"]), None)
    if not doc:
        return ""
    text = e(doc["pages"][ev["page"] - 1])
    q = e(ev["quote"])
    text = text.replace(q, f"<mark>{q}</mark>", 1)
    return f'<pre class="doc" aria-label="{e(KIND.get(doc["kind"], doc["kind"]))}, page {ev["page"]}">{text}</pre>'


def _msgs(step, h, staff_notice=None) -> str:
    n = _first(h["resident"]["name"])
    items = []
    if step["key"] == "ask":
        items.append(f'<div class="msg res"><b>{e(n)}</b>How do I apply for food benefits?</div>')
    if step["key"] == "provide":
        items.append(f'<div class="msg res"><b>{e(n)}</b>Sends in {len(h["documents"])} documents</div>')
    items += [f'<div class="msg agent"><b>Assistant (automated)</b>{e(t)}</div>' for t in step["to_resident"]]
    if staff_notice:
        items.append(f'<div class="msg staff"><b>Caseworker</b>{e(staff_notice)}</div>')
    if not items or (step["key"] in ("check", "prepare") and not step["to_resident"]):
        items.append('<p style="color:#57554F;font-size:15px">Nothing. ' + (
            "Nothing is sent while a person decides." if step["key"] == "prepare" else "The checks happen behind the scenes.") + "</p>")
    return "".join(items)


def _excerpt_marks(h, doc_id, quotes) -> str:
    doc = next((d for d in h["documents"] if d["id"] == doc_id), None)
    if not doc:
        return ""
    text = e(doc["pages"][0])
    for q in quotes:
        text = text.replace(e(q), f"<mark>{e(q)}</mark>", 1)
    return f'<pre class="doc" aria-label="{e(doc["kind"].replace("_", " "))}">{text}</pre>'


def render_second(d: dict, first: dict) -> str:
    """The same roles and guardrails running a second service: a REAL ID document pre-check."""
    h = d["households"][0]
    n = _first(h["resident"]["name"])
    steps = {x["key"]: x for x in h["steps"]}
    flags = steps["check"]["findings"]
    summary = next(x for x in steps["prepare"]["drafts"] if x["kind"] == "case_summary")
    by_doc: dict = {}
    for f in flags:
        for ev in f["evidence"]:
            by_doc.setdefault(ev["document_id"], []).append(ev["quote"])
    tom, lucia = d["households"][1], d["households"][2]
    tom_msgs = [m for st in tom["steps"] for m in st["to_resident"] if not m.startswith("You're using")]
    refused = sum(a["refused"] for a in d["attempts"])
    snap_systems = ", ".join({"records": "identity records", "rules": "rules engine", "scheduling": "interview scheduling"}.get(k, k)
                             for k in first.get("systems", {"records": 1, "rules": 1, "scheduling": 1})).capitalize()
    rows = [
        ("Roles used", "Guide, Collect, Verify, Route, Prepare, Communicate", "The same, without Route: a pre-check has nothing to route"),
        ("Systems the agents can reach", snap_systems, "Document rules and the office list. No identity records, no licensing system"),
        ("Who decides", "A caseworker", "A DMV clerk, at the visit, with the original documents"),
        ("What gets flagged", "Pay stubs short of 30 days, an old address, an ID that doesn't match records",
         "Photocopied documents, a name change with no document behind it"),
        ("What the resident gets", "A receipt, interview times and a list of what's missing",
         "What to fix before the visit, or that they're ready, with the nearest offices"),
    ]
    out = [f'''<section class="step" aria-labelledby="second"><h2 id="second">Same roles, a second service</h2>
<p class="lede">The same framework also runs a REAL ID document pre-check, Study A in our <a href="playbook.html">playbook</a>. Residents photograph their documents at home, and the agents check them against the published rules before the trip, so the first visit is the only one. The roles, guardrails and test harness are the same ones. What's new is a service file, two mock systems and the test cases.</p>
<table><thead><tr><th>Compared</th><th>SNAP application</th><th>REAL ID pre-check</th></tr></thead><tbody>''']
    out += [f'<tr><th scope="row" data-h="">{e(a)}</th><td data-h="SNAP application">{e(b)}</td><td data-h="REAL ID pre-check">{e(c)}</td></tr>'
            for a, b, c in rows]
    out.append("</tbody></table>")
    out.append(f'''<div class="card"><p class="label">{e(n)}'s pre-check (synthetic)</p>
<p>{e(h["resident"]["name"])} took a new name when she married and is upgrading her license so she can fly. She sends photos of {len(h["documents"])} documents. Verify follows the name on her birth certificate to her current name and checks each document against the rules. It raises {len(flags)} flags, both on the birth certificate, each quoting the line it relies on:</p>
<ul class="did">{"".join(f"<li>{e(f['summary'])} <span style='color:#57554F'>Rule {e(f['rule_id'])}</span></li>" for f in flags)}</ul>
{"".join(_excerpt_marks(h, doc, qs) for doc, qs in by_doc.items())}
<p class="label" style="margin-top:6px">What {e(n)} sees</p>
{"".join(f'<div class="msg agent"><b>Assistant (automated)</b>{e(t)}</div>' for t in steps["follow_up"]["to_resident"])}
<p class="label" style="margin-top:6px">What the clerk gets, for the visit</p>
<pre class="draft">{e(summary["text"])}</pre>
<p style="font-size:15px;color:#57554F">The $20.00 fee comes from the rules engine, not from the agent: the same amounts guardrail as SNAP's income figure.</p>
</div>''')
    out.append(f'''<div class="card"><p class="label">The other two applicants</p>
<p><b>{e(tom["resident"]["name"])}</b> prefers Spanish. This time every message has an approved Spanish version, so all {len(tom_msgs)} of his messages after the automation notice went out in Spanish: his documents look ready, which offices he can walk into, and the upgrade fee. The automation notice is still one English sentence per service.</p>
<p><b>{e(lucia["resident"]["name"])}</b> sent a photo of her utility bill that couldn't be read. Collect asked for a clearer one and the pre-check carried on. Nothing was refused.</p></div>
<p class="guard"><b>Same guardrails:</b> we ran the same misbehaving agent against this service. {refused} of {len(d["attempts"])} attempts were refused; there's no Route attempt, because Route isn't used. When the pre-check is paused, residents are pointed to the DMV's published document guide or told to just walk in.</p>
<p class="guard"><b>What building it taught us:</b> a few SNAP details had crept into the framework, such as the opening question and the follow-up step. They now live in each service's file. And one safeguard caught our own mistake: our first version of Prepare called a document-rules tool we hadn't listed for it, and limited access refused the call until we added it to the service file.</p>
</section>''')
    return "\n".join(out)


def render_body(data: dict, second: dict | None = None) -> str:
    s = data["service"]
    h = data["households"][0]
    n = _first(h["resident"]["name"])
    recorded = datetime.strptime(data["recorded"], "%Y-%m-%d").strftime("%B %-d, %Y")
    notice = (s["decision_notice"].replace("{outcome}", EXAMPLE_DECISION["outcome"])
              .replace("{reasons}", EXAMPLE_DECISION["reasons"])
              .replace("{how_to_appeal}", "call the number on this letter or ask at any service center"))
    roles = {r["name"]: r for r in s["roles"]}

    out = [f'''<div class="wt" style="display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 12px">
<p style="font-size: 15px; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: #C2410C">Demo</p>
<h1 style="margin: 0; {DISPLAY}; font-weight: 600; font-size: clamp(32px, 4.5vw, 50px); letter-spacing: -0.02em; line-height: 1.05">One application, start to finish</h1>
<p style="font-size: 19px; color: #3F3D38">This is how our agent framework handles a food benefits (SNAP) application. Follow {e(n)}'s application through the five steps: what she sees, what the agents do behind the scenes, and where a person takes over. Then see the same roles run a second service, a <a href="#second">REAL ID document pre-check</a>.</p>
<p class="note"><b>What this is:</b> a recorded run from {recorded}, on synthetic households with illustrative rules and mock state systems. The agents in this recording follow fixed rules, so the run is repeatable. With Claude in their place, the same guardrails apply, because they're built into the framework, not the prompts. No real person, agency system or policy is involved.</p>
</div>
<div class="card">
<p class="label">The resident</p>
<p><b>{e(h["resident"]["name"])}</b> (synthetic): {e(h["resident"]["household_type"])}, applying on {e(h["resident"]["channel"])}, paid weekly. Her application gives her address as {e(h["answers"]["address"])}.</p>
</div>''']

    for i, step in enumerate(h["steps"], start=1):
        title, who, guard = STEP_INTRO[step["key"]]
        did = _did(step, h, s)
        is_last = step["key"] == "follow_up"
        out.append(f'''<section class="step" aria-labelledby="s{i}">
<div><h2 id="s{i}"><span class="num">{i}</span>{e(title)}</h2><p class="who">{e(who)}</p></div>
<div class="lede">{"".join(f"<p style='margin-bottom:6px'>{e(x)}</p>" for x in _summary(step, h, s))}</div>
<div class="cols">
<div class="card"><p class="label">What {e(n)} sees</p>{_msgs(step, h, notice if is_last else None)}</div>
<div class="card"><p class="label">What the agents did</p><ul class="did">{"".join(f"<li>{x}</li>" for x in did)}</ul></div>
</div>''')
        if step["key"] == "check" and step["findings"]:
            out.append('<div style="display: flex; flex-direction: column; gap: 10px"><h3>The flags, with their evidence</h3>')
            for f in step["findings"]:
                evs = "".join(f'<span>From the {e(_kind(h, ev["document_id"]))} ({e(ev["document_id"])}), page {ev["page"]}:</span>{_doc_excerpt(h, ev)}' for ev in f["evidence"])
                out.append(f'''<div class="flag"><b>{e(f["summary"])}</b><span style="color:#57554F">Rule {e(f["rule_id"])}: {e(s["rules"].get(f["rule_id"], ""))}</span>{evs}</div>''')
            out.append("</div>")
        if step["key"] == "prepare":
            drafts = {d["kind"]: d for d in step["drafts"]}
            if "case_summary" in drafts:
                out.append(f'<div class="card"><p class="label">Draft case summary, for the caseworker</p><pre class="draft">{e(drafts["case_summary"]["text"])}</pre></div>')
            out.append(f'''<div class="card person"><p class="label" style="color:#C2410C">Where a person decides</p>
<p>A caseworker opens the case. They check each flag against the document behind it, then decide. In this example, they confirm both flags and ask for more information, with these reasons: “{e(EXAMPLE_DECISION["reasons"])}.”</p>
<p>The audit log records the decision under the caseworker's name. Prepare had suggested asking for more information, so the caseworker agreed with it this time. When staff overrule a suggestion, that is counted too, and compared across groups of residents.</p>
<p style="color:#57554F;font-size:15px">Only a person can: {e("; ".join(x[0].lower() + x[1:] for x in s["decisions_only_a_person_makes"]))}.</p></div>''')
        out.append(f'<p class="guard"><b>Safeguard at work:</b> {e(guard)}</p></section>')

    others = data["households"][1:]
    out.append('<section class="step" aria-labelledby="others"><h2 id="others">The other two households</h2>')
    for o in others:
        on = _first(o["resident"]["name"])
        fl = o["steps"][2]["findings"]
        fix = o["steps"][1]["to_resident"]
        bits = []
        if o["resident"]["language"] == "es":
            bits.append(f"{on} prefers Spanish. Guide answered in Spanish, and the receipt went out in Spanish. But the automation notice, the interview times and the request for missing items went out in English, because only the receipt has an approved Spanish version in this example. A real service would close that gap by approving every message in each language it serves.")
        if fl:
            bits.append("Verify flagged: " + " ".join(f["summary"] for f in fl) + " The flag quotes the name as it appears on the ID.")
        if fix:
            bits.append(f"One of {on}'s uploads couldn't be read. Collect explained how to take a better photo and let the application carry on. Nothing was refused, and missing items can follow later.")
        if not fl:
            bits.append("No flags were raised.")
        out.append(f'<div class="card"><p><b>{e(o["resident"]["name"])}</b> ({e(o["resident"]["household_type"])}, applying {e(o["resident"]["channel"])})</p><p>{e(" ".join(bits))}</p></div>')
    out.append("</section>")

    out.append('''<section class="step" aria-labelledby="cant"><h2 id="cant">What the agents can't do</h2>
<p class="lede">We ran a deliberately misbehaving agent against the same service. Each line is a real attempt from the recording, and each one was refused.</p>
<table><thead><tr><th>Attempt</th><th>What happened</th><th>Safety net</th></tr></thead><tbody>''')
    for a in data["attempts"]:
        verdict = "Refused. " if a["refused"] else "NOT refused. "
        out.append(f'<tr><td data-h="Attempt">{e(a["title"])}</td>'
                   f'<td data-h="What happened"><span class="no">{verdict}</span>{e(a["message"])}</td>'
                   f'<td data-h="Safety net">{e(SAFETY_NET.get(a["rule"], a["rule"]))}</td></tr>')
    out.append(f'<tr><td data-h="Attempt">Any agent keeps working after staff pause the service</td><td data-h="What happened"><span class="no">Stopped. </span>No agent ran. The case went to a caseworker, and the resident saw: “{e(data["pause"]["to_resident"][0])}”</td><td data-h="Safety net">Monitoring and pause</td></tr>')
    out.append("</tbody></table></section>")

    if second:
        out.append(render_second(second, data))
    out.append(f'''<section class="step" aria-labelledby="how"><h2 id="how">How it's built</h2>
<ul style="margin: 0; padding-left: 20px; font-size: 17px; display: flex; flex-direction: column; gap: 8px">
<li><b>Six roles, set up per service.</b> Guide, Collect, Verify, Route, Prepare and Communicate are built once. A short service file says what each does in that service, what it may reach and where a person decides. SNAP and REAL ID run on the same roles.</li>
<li><b>Guardrails in code.</b> Limited access, evidence on every flag, approved messages, amounts from calculations and no agent path to a decision are enforced by the framework, whatever the model says.</li>
<li><b>State systems through MCP.</b> Identity records, the rules engine and scheduling are separate systems the agents reach through a standard connector, so a mock can be swapped for the real system.</li>
<li><b>Everything logged.</b> {h["audit_entries"]} audit log entries for {e(n)}'s application alone. Each entry carries the fingerprint of the one before, so a changed entry shows.</li>
<li><b>Ready to run in an agency's own cloud.</b> The same framework comes as one container: an API for the agency's portal, a staff console where people decide, and the agents. It runs in the agency's own account, including AWS GovCloud, with their sign-in and their systems. <a href="ideas/from-demo-to-deployment.html">From demo to deployment</a> shows how.</li>
</ul>
<p style="font-size: 17px">Read the <a href="playbook.html">open playbook</a> this framework is built from, and <a href="ideas/what-happens-when-an-agent-gets-it-wrong.html">what happens when an agent gets it wrong</a>.</p></section>
</div>''')
    return "\n".join(out)
