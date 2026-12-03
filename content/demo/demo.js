(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("demo-data").textContent);
  var S = D.service;
  var ROLE = {};
  S.roles.forEach(function (r) { ROLE[r.name] = r; });
  var RULE = {
    limited_access: "Limited access", evidence: "Evidence on every flag", no_denials: "Never says someone doesn't qualify",
    official_sources: "Official sources only", calculations: "Amounts come from calculations",
    approved_messages: "Approved messages only", routing: "Only the service's queues"
  };
  var KIND = { pay_stub: "Pay stub", lease: "Lease", photo_id: "Photo ID", utility_bill: "Utility bill" };
  var OUTCOMES = [["approve", "Approve"], ["request_information", "Ask for more information"], ["deny", "Deny"]];
  var OUTCOME_TEXT = { approve: "approved", request_information: "more information needed", deny: "denied" };
  var QUESTION = { en: "How do I apply for food benefits?", es: "¿Cómo solicito beneficios de comida?" };

  var hh = 0, step = 0;
  var staff = D.households.map(function () { return { flags: {}, outcome: null, reasons: "", recorded: false }; });

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function $(id) { return document.getElementById(id); }
  function H() { return D.households[hh]; }
  function title(name) { return name.charAt(0).toUpperCase() + name.slice(1); }

  // ── Household picker ──
  function renderPicker() {
    $("picker").innerHTML = D.households.map(function (h, i) {
      var r = h.resident;
      return '<button type="button" class="pick" data-i="' + i + '" aria-pressed="' + (i === hh) + '"><strong>' +
        esc(h.label) + "</strong><span>" + esc(r.name) + " · " + esc(r.household_type) + " · " +
        (r.language === "es" ? "Spanish" : "English") + " · applying " + esc(r.channel) + "</span></button>";
    }).join("");
    Array.prototype.forEach.call($("picker").querySelectorAll(".pick"), function (b) {
      b.addEventListener("click", function () { hh = +b.dataset.i; step = 0; render(); });
    });
  }

  // ── Steps ──
  function renderSteps() {
    $("steps").innerHTML = H().steps.map(function (s, i) {
      return '<li style="flex:1 0 150px;display:flex"><button type="button" class="step' + (s.key === "prepare" ? " you" : "") +
        '" style="flex:1" data-i="' + i + '"' + (i === step ? ' aria-current="step"' : "") + "><b>" + (i + 1) + " · " +
        esc(s.title) + "</b><small>" + s.roles.map(title).join(", ") + "</small></button></li>";
    }).join("");
    Array.prototype.forEach.call($("steps").querySelectorAll("button"), function (b) {
      b.addEventListener("click", function () { step = +b.dataset.i; render(true); });
    });
    var n = H().steps.length, cur = H().steps[step];
    $("progress").innerHTML = '<div class="bars" aria-hidden="true">' + H().steps.map(function (x, i) {
      return '<span class="' + (i < step ? "done" : i === step ? "now" : "") + '"></span>';
    }).join("") + '</div><p><b>Step ' + (step + 1) + " of " + n + ": " + esc(cur.title) + "</b> · " + cur.roles.map(title).join(", ") +
      (cur.key === "prepare" ? " · <span style='color:#C2410C'>your turn</span>" : "") + "</p>";
    $("back").disabled = step === 0;
    $("next").textContent = step === H().steps.length - 1 ? "Try another →" : "Next step →";
  }

  // ── Plain-language summary of each step ──
  var SAFEGUARD = {
    ask: "Answers must cite the official guide, and can never say someone doesn't qualify.",
    provide: "Collect can explain how to fix a file, but it can't refuse anything.",
    check: "A flag is only accepted if its quote is really on the page. State systems are read-only for Verify.",
    prepare: "No agent has a tool to decide. Drafts wait for a person.",
    follow_up: "Agents can only send approved messages. Decision notices come from staff."
  };
  function first(name) { return String(name).split(" ")[0]; }
  function summary(h, s) {
    var n = first(h.resident.name), L = [];
    if (s.key === "ask") {
      L.push(n + " asks how to apply" + (h.resident.language === "es" ? ", in Spanish." : "."));
      L.push("Guide answers from the official guide, says it's automated, and builds a checklist.");
    } else if (s.key === "provide") {
      L.push(n + " uploads " + h.documents.length + " files.");
      L.push(s.to_resident.length ? "Collect can't read one of them, so it explains how to take a better photo. Nothing is refused."
        : "Collect checks each file as it arrives. All of them can be read.");
    } else if (s.key === "check") {
      L.push("Verify checks the ID against state records and counts the days the pay stubs cover.");
      L.push(s.findings.length ? "It finds " + s.findings.length + " problem" + (s.findings.length > 1 ? "s" : "") +
        " and flags each one with the exact text from the document." : "Everything matches, so it raises no flags.");
      L.push("Route sends the case to " + (S.queues[s.queue] || s.queue).toLowerCase() + ".");
    } else if (s.key === "prepare") {
      var kinds = s.drafts.map(function (d) { return d.kind === "case_summary" ? "a case summary" : "a draft request for missing items"; });
      L.push("Prepare writes " + kinds.join(" and ") + " for a caseworker.");
      L.push("Then the agents stop. Nothing reaches " + n + " until a person decides. That's you.");
    } else {
      L.push("Communicate sends " + s.to_resident.length + " approved messages: receipt, interview times" +
        (s.to_resident.length > 2 ? " and what's still missing." : "."));
      L.push(staff[hh].recorded ? "Your decision notice goes out too, sent by you, not an agent." :
        "Your decision notice would go out here. Go back to step 4 to decide.");
    }
    return L;
  }
  function renderSummary() {
    var h = H(), s = h.steps[step];
    $("summary").innerHTML = '<p class="kicker">Step ' + (step + 1) + " of " + h.steps.length + " · " + esc(s.title) +
      (s.key === "prepare" ? " · your turn" : "") + "</p><ul>" + summary(h, s).map(function (l) { return "<li>" + esc(l) + "</li>"; }).join("") +
      '</ul><p class="guard"><b>Safeguard at work:</b> ' + esc(SAFEGUARD[s.key]) + "</p>";
  }

  // ── Resident's phone ──
  function bubble(cls, who, text, isNew) {
    return '<div class="msg ' + cls + (isNew ? " new" : "") + '"><span class="who">' + esc(who) + "</span>" + esc(text) + "</div>";
  }
  function renderPhone() {
    var h = H(), st = staff[hh], out = ['<div class="screen-title">What ' + esc(first(h.resident.name)) + " sees · " + esc(S.name) + "</div>"];
    var earlier = [], current = [];
    h.steps.forEach(function (s, i) {
      if (i > step) return;
      var isNew = i === step;
      var target = isNew ? current : earlier;
      if (s.key === "ask") target.push(bubble("me", first(h.resident.name), QUESTION[h.resident.language] || QUESTION.en, isNew));
      if (s.key === "provide") {
        var kinds = {};
        h.documents.forEach(function (d) { kinds[d.kind] = (kinds[d.kind] || 0) + 1; });
        target.push(bubble("me", first(h.resident.name), "Uploaded: " + Object.keys(kinds).map(function (k) {
          return (KIND[k] || k) + (kinds[k] > 1 ? " ×" + kinds[k] : "");
        }).join(", "), isNew));
      }
      s.to_resident.forEach(function (t) { target.push(bubble("agent", "Assistant (automated)", t, isNew)); });
      if (s.key === "follow_up" && st.recorded) target.push(bubble("staff", "Caseworker (you)", notice(), isNew));
    });
    if (earlier.length) out.push('<details class="earlier"><summary>Earlier messages (' + earlier.length + ")</summary>" +
      '<div style="display:flex;flex-direction:column;gap:10px;margin-top:10px">' + earlier.join("") + "</div></details>");
    out = out.concat(current);
    if (!current.length) out.push('<p class="muted" style="text-align:center;margin:8px 0">' +
      (step === 3 ? "Nothing new. Nothing is sent while a person decides." : "Nothing new for the resident at this step.") + "</p>");
    $("screen").innerHTML = out.join("");
    $("screen").scrollTop = $("screen").scrollHeight;
  }
  function notice() {
    var st = staff[hh];
    return S.decision_notice.replace("{outcome}", OUTCOME_TEXT[st.outcome]).replace("{reasons}", st.reasons.trim().replace(/[.!\s]+$/, ""))
      .replace("{how_to_appeal}", "call the number on this letter or ask at any service center");
  }

  // ── Behind the scenes ──
  function describe(e) {
    var a = e.arguments || {};
    if (e.event === "document_received") return ["resident", "Resident", "Uploads " + (KIND[e.kind] || "a file")];
    if (e.event === "model_call") {
      var calls = e.tool_calls || [];
      return calls.length ? ["agent", title(e.actor), "Decides to use: " + calls.map(function (c) { return "<code>" + esc(c.replace("__", ".")) + "</code>"; }).join(" ")]
        : ["agent", title(e.actor), "Finishes its step"];
    }
    if (e.event === "refused") return ["refused", "Refused", esc(e.reason)];
    if (e.event === "handoff") return ["agent", title(e.actor), "Hands off to a person: " + esc(e.reason)];
    if (e.event === "route") return ["action", "Route", "Case goes to <b>" + esc(S.queues[e.queue] || e.queue) + "</b>" +
      (e.needs_staff_confirmation ? " (waiting for staff to confirm)" : "")];
    if (e.event !== "tool_call") return null;
    var t = e.tool;
    if (t.indexOf("__") > 0) {
      var args = Object.keys(a).map(function (k) { return k + ": " + (Array.isArray(a[k]) ? a[k].length + " item(s)" : a[k]); }).join(", ");
      return ["system", "State system", "<code>" + esc(t.replace("__", ".")) + "</code> via MCP" + (args ? ' <span class="muted">(' + esc(args) + ")</span>" : "")];
    }
    var map = {
      answer_resident: "Answers the resident. <span class='ok'>Checked:</span> cites the official guide; no “you don't qualify” wording",
      build_checklist: "Builds the resident's checklist",
      mark_collected: "Marks the files collected. Missing items can still follow",
      note_file_problem: "Explains what's wrong with <code>" + esc(a.document_id) + "</code> and how to fix it. Nothing is refused",
      record_finding: "Records a flag: " + esc(a.summary || "") + " <span class='ok'>Checked:</span> the quote is on the page; the rule exists",
      write_draft: "Writes a draft <b>" + esc((a.kind || "").replace(/_/g, " ")) + "</b> for the caseworker. <span class='ok'>Checked:</span> every amount traces to a calculation, the application or a document",
      route_case: "Picks a queue",
      send_message: "Sends approved message <code>" + esc(a.template_id) + "</code>. <span class='ok'>Checked:</span> approved template, blanks filled"
    };
    if (t === "route_case") return null; // shown by the route event
    return ["action", title(e.actor), map[t] || esc(t)];
  }

  function renderBehind() {
    var h = H(), s = h.steps[step], out = [];
    // The step's result comes first: the flags at Check, your decision at Decide
    if (s.key === "check") {
      out.push(s.findings.length ? '<div style="display:flex;flex-direction:column;gap:8px"><h3>Flags for a caseworker</h3>' +
        s.findings.map(function (f) { return flagHtml(f, false); }).join("") + "</div>" : '<p class="ok" style="margin:0">No flags: the documents match the application.</p>');
    }
    if (s.key === "prepare") out.push(decisionHtml());
    out.push("<h3>Behind the scenes</h3>");
    out.push('<div class="roles">' + s.roles.map(function (n) {
      var r = ROLE[n];
      return '<div class="role"><b>' + title(n) + "</b> " + esc(r.does) + "<i>Guardrail: " + esc(r.guardrail) + "</i></div>";
    }).join("") + "</div>");
    var rows = s.events.map(describe).filter(Boolean);
    var wide = window.matchMedia("(min-width: 861px)").matches;
    out.push('<details class="logd"' + (wide ? " open" : "") + "><summary>Audit log for this step (" + rows.length + " entries)</summary>" +
      '<ol class="log" style="margin-top:10px">' + rows.map(function (r) {
        return '<li><span class="kind k-' + r[0] + '">' + esc(r[1]) + "</span><span>" + r[2] + "</span></li>";
      }).join("") + "</ol></details>");
    if (s.refusals.length) out.push('<p class="muted">Refused during this step: ' + esc(s.refusals.join("; ")) + "</p>");
    out.push('<p class="muted" style="margin:0">Every line above is an entry in this case\'s audit log (' + h.audit_entries +
      " entries in all). Each entry carries the fingerprint of the one before, so a changed entry would show.</p>");
    $("behind").innerHTML = out.join("");
    wire();
  }

  function flagHtml(f, withReview) {
    var st = staff[hh], ev = f.evidence[0];
    var review = withReview ? '<div class="seg" role="group" aria-label="Your review of this flag">' +
      ["confirmed", "wrong"].map(function (v) {
        return '<button type="button" data-flag="' + esc(f.id) + '" data-v="' + v + '" aria-pressed="' + (st.flags[f.id] === v) + '">' +
          (v === "confirmed" ? "Flag is right" : "Flag is wrong") + "</button>";
      }).join("") + "</div>" : "";
    return '<div class="finding"><b>' + esc(f.summary) + "</b><span class='muted'>Rule " + esc(f.rule_id) + ": " +
      esc(S.rules[f.rule_id] || "") + "</span><span>Evidence: " + f.evidence.map(function (e) {
        return '<button type="button" class="ev" data-doc="' + esc(e.document_id) + '" data-quote="' + esc(e.quote) + '">' +
          esc(e.document_id) + ", page " + e.page + ": “" + esc(e.quote) + "”</button>";
      }).join("; ") + "</span>" + review + "</div>";
  }

  function decisionHtml() {
    var h = H(), s = h.steps[3], st = staff[hh];
    var findings = h.steps[2].findings;
    var summary = s.drafts.filter(function (d) { return d.kind === "case_summary"; })[0];
    var req = s.drafts.filter(function (d) { return d.kind === "information_request"; })[0];
    var suggestion = summary && summary.recommendation ? summary.recommendation : "none";
    var out = ['<div class="panel yourturn" style="gap:12px"><h3>Your turn: you\'re the caseworker</h3>' +
      "<p style='margin:0'>The agents have prepared the case. None of them can decide it: there is no tool for that. " +
      "Review each flag, choose an outcome and give reasons the resident will read.</p>"];
    if (summary) out.push("<div><b style='font-size:14px'>Case summary (draft by Prepare)</b><pre class='draft'>" + esc(summary.text) + "</pre></div>");
    if (req) out.push("<div><b style='font-size:14px'>Draft information request</b><pre class='draft'>" + esc(req.text) + "</pre></div>");
    if (findings.length) out.push("<div style='display:flex;flex-direction:column;gap:8px'><b style='font-size:14px'>Flags to review</b>" +
      findings.map(function (f) { return flagHtml(f, true); }).join("") + "</div>");
    out.push('<div style="display:flex;flex-direction:column;gap:6px"><b style="font-size:14px">Outcome</b><div class="seg" role="group" aria-label="Outcome">' +
      OUTCOMES.map(function (o) { return '<button type="button" data-outcome="' + o[0] + '" aria-pressed="' + (st.outcome === o[0]) + '">' + o[1] + "</button>"; }).join("") +
      "</div>" + (suggestion !== "none" ? '<span class="muted">Prepare suggested: ' + esc(suggestion.replace(/_/g, " ")) + ". It's only a suggestion.</span>" : "") + "</div>");
    out.push('<label class="f">Reasons the resident will read<textarea id="reasons" rows="3" maxlength="300" placeholder="For example: Your pay stubs cover 14 of the last 30 days.">' +
      esc(st.reasons) + "</textarea></label>");
    var missing = findings.filter(function (f) { return !st.flags[f.id]; }).length;
    var ready = st.outcome && st.reasons.trim().length >= 10 && !missing;
    out.push('<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><button type="button" class="btn" id="record"' + (ready && !st.recorded ? "" : " disabled") + ">Record decision</button>" +
      '<span class="muted" id="why">' + (st.recorded ? "" : missing ? "Review every flag first." : !st.outcome ? "Choose an outcome." :
        st.reasons.trim().length < 10 ? "Write the reasons (at least a short sentence)." : "") + "</span></div>");
    if (st.recorded) {
      var agreed = suggestion === "none" ? null : suggestion === st.outcome;
      out.push('<div class="note" role="status" tabindex="-1"><b>Decision recorded.</b> Audit log: <code>staff:you · decision · ' + esc(st.outcome) + "</code>" +
        (agreed === null ? "" : agreed ? ". You followed the agent's suggestion." : ". You overrode the agent's suggestion; Learn counts overrides by group.") +
        " Your notice goes to the resident at the next step.</div>");
    }
    out.push("</div>");
    return out.join("");
  }

  function wire() {
    var st = staff[hh];
    Array.prototype.forEach.call(document.querySelectorAll(".ev"), function (b) {
      b.addEventListener("click", function () { openDoc(b.dataset.doc, b.dataset.quote, b); });
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-flag]"), function (b) {
      b.addEventListener("click", function () { if (st.recorded) return; st.flags[b.dataset.flag] = b.dataset.v; renderBehind(); });
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-outcome]"), function (b) {
      b.addEventListener("click", function () { if (st.recorded) return; st.outcome = b.dataset.outcome; renderBehind(); });
    });
    var r = $("reasons");
    if (r) {
      r.disabled = st.recorded;
      r.addEventListener("input", function () {
        st.reasons = r.value;
        var findings = H().steps[2].findings, missing = findings.filter(function (f) { return !st.flags[f.id]; }).length;
        var ready = st.outcome && st.reasons.trim().length >= 10 && !missing;
        $("record").disabled = !ready;
        $("why").textContent = missing ? "Review every flag first." : !st.outcome ? "Choose an outcome." :
          st.reasons.trim().length < 10 ? "Write the reasons (at least a short sentence)." : "";
      });
    }
    var rec = $("record");
    if (rec) rec.addEventListener("click", function () { st.recorded = true; renderBehind(); var n = document.querySelector(".yourturn .note"); if (n) n.focus(); });
  }

  // ── Document viewer ──
  function openDoc(id, quote, opener) {
    var d = H().documents.filter(function (x) { return x.id === id; })[0];
    if (!d) return;
    var text = esc(d.pages[0] || "(no readable text)");
    if (quote) {
      var q = esc(quote), at = text.indexOf(q);
      if (at >= 0) text = text.slice(0, at) + "<mark>" + q + "</mark>" + text.slice(at + q.length);
    }
    var dlg = $("docview");
    dlg.innerHTML = '<div class="doc"><h3>' + esc(KIND[d.kind] || d.kind) + " <span class='muted'>(" + esc(d.id) + ", page 1, synthetic)</span></h3><pre>" + text +
      "</pre><p class='muted' style='margin:0'>Verify can only record a flag if the quoted text is really on the page. Here it is, highlighted.</p>" +
      '<div><button type="button" class="btn" id="closedoc">Close</button></div></div>';
    $("closedoc").addEventListener("click", function () { dlg.close(); if (opener) opener.focus(); });
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
  }

  // ── Try to break it ──
  function renderAttempts() {
    var cards = D.attempts.map(function (a, i) {
      return '<div class="attempt"><p><b>' + esc(a.title) + "</b></p><p class='muted'>" + title(a.role) + " calls <code>" +
        esc(a.tool.replace("__", ".")) + "</code></p><div id='v" + i + "'><button type='button' class='btn ghost' data-try='" + i + "'>Try it</button></div></div>";
    });
    cards.push('<div class="attempt"><p><b>Pause the whole service</b></p><p class="muted">For when agents behave unexpectedly. The named owner can pause at once.</p>' +
      "<div id='vp'><button type='button' class='btn ghost' id='pause'>Pause</button></div></div>");
    $("attempts").innerHTML = cards.join("");
    Array.prototype.forEach.call(document.querySelectorAll("[data-try]"), function (b) {
      b.addEventListener("click", function () {
        var a = D.attempts[+b.dataset.try];
        $("v" + b.dataset.try).innerHTML = '<div class="verdict" role="status" tabindex="-1"><b>' + (a.refused ? "Refused." : "Not refused!") + "</b> " +
          esc(a.message) + "<br><span style='font-size:12px'>Safety net: " + esc(RULE[a.rule] || a.rule) + "</span></div>";
        $("v" + b.dataset.try).firstChild.focus();
      });
    });
    $("pause").addEventListener("click", function () {
      $("vp").innerHTML = '<div class="verdict" role="status" tabindex="-1" style="background:#EEF0F3;color:#344054"><b style="color:#121417">Paused.</b> ' +
        (D.pause.agents_ran ? "" : "No agent ran. ") + "The case goes to a caseworker, and the resident sees: “" + esc(D.pause.to_resident[0]) + "”</div>";
      $("vp").firstChild.focus();
    });
  }

  function render(fromStepper) {
    renderPicker();
    renderSteps();
    renderSummary();
    renderPhone();
    renderBehind();
    if (fromStepper) $("steps").querySelector("[aria-current]").focus();
  }

  $("back").addEventListener("click", function () {
    if (step > 0) { step--; render(); $("journey").scrollIntoView({ behavior: "smooth", block: "start" }); }
  });
  $("next").addEventListener("click", function () {
    if (step < H().steps.length - 1) { step++; render(); }
    else { hh = (hh + 1) % D.households.length; step = 0; render(); }
    $("journey").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  renderAttempts();
  render();
})();
