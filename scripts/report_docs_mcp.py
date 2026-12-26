#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check public documentation measurements and regenerate the Markdown tables offline."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

FOLDER = Path(__file__).resolve().parents[1] / "docs" / "benchmarks"
AGENTS = {"codex": "Codex", "claude": "Claude Code"}
SETS = {"original": "Original", "transfer": "Transfer", "heldout": "Adapters",
        "integrations": "Integrations", "operations": "Operations", "interfaces": "Interfaces"}
FIRST_BUILD = {"original": "Original", "transfer": "Compact", "heldout": "Coverage",
               "integrations": "Tables", "operations": "Selection", "interfaces": "Fields"}
REPLAYS = {("Compact", "Coverage"): "replay.json", ("Coverage", "Tables"): "table-replay.json",
           ("Tables", "Selection"): "selection-replay.json", ("Selection", "Fields"): "fields-replay.json"}
COUNTERS = {
    "correct", "main_input", "cache_reads", "main_output", "helper_uncached", "elapsed_ms",
    "web_calls", "packages", "first_guides", "first_terms", "publisher_terms", "order",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    require(isinstance(value, str) and re.fullmatch("[a-f0-9]{64}", value), "Invalid SHA-256")


def possible(task):
    # Some questions require calculation or a value from the scenario.
    return sum(map(len, task.get("term_patterns", task["key"])))


def score(task, reply):
    """Apply the live trial's eight checks to a new reply without storing the text."""
    text = re.sub(r"^\s*`{3}(?:json)?\s*|\s*`{3}\s*$", "", reply, flags=re.I)
    try:
        result = json.loads(text)
    except ValueError:
        return 0
    if not isinstance(result, dict):
        return 0
    correct = 0
    for provider, key in zip(("openai", "anthropic"), task["key"]):
        values = result.get(provider)
        if not isinstance(values, list):
            continue
        for value, expected in zip(values, key):
            if isinstance(value, str):
                value = value.strip().strip("`").strip()
                if isinstance(expected, int) and re.fullmatch(r"\d+|\d{1,3}(?:,\d{3})+", value):
                    value = int(value.replace(",", ""))
            correct += not isinstance(value, bool) and value == expected
    return correct


def validate(tasks, measurements):
    """Restrict records to counters and labels. Reject incomplete or unpaired trials."""
    require(set(tasks) == SETS.keys(), "Unexpected task sets")
    for cohort in tasks.values():
        digest(cohort["protocol_sha256"])
        require(len(cohort["tasks"]) == 4, "Expected four tickets")
        for task in cohort["tasks"].values():
            require(task["prompt_sha256"] == hashlib.sha256(task["prompt"].encode()).hexdigest(),
                    "Prompt differs from frozen hash")
            require(list(map(len, task["key"])) == [4, 4], "Expected eight answer fields")
            require(len(task["reference_pages"]) == 2, "Expected two reference pages")
            for page in task["reference_pages"]:
                digest(page["sha256"])
    require(set(measurements) == {"wheels", "rounds"}, "Unexpected result type")
    wheels = measurements["wheels"]
    for name, checksum in wheels.items():
        require(re.fullmatch(r"[A-Za-z0-9_-]{1,24}", name), "Invalid build label")
        digest(checksum)
    seen = set()
    orders = {}
    for group in measurements["rounds"]:
        require(set(group) == {"build", "task_set", "round", "archive_sha256", "sessions"},
                "Unexpected round field")
        build, kind, rep = group["build"], group["task_set"], group["round"]
        key = (build, kind, rep)
        require(build in wheels and kind in SETS and rep in (1, 2) and key not in seen, f"Invalid round {key}")
        digest(group["archive_sha256"])
        seen.add(key)
        tickets = tasks[kind]["tasks"]
        expected = {(a, t, m) for a in AGENTS for t in tickets for m in ("web", "mcp")}
        order = {agent: {} for agent in AGENTS}
        for row in group["sessions"]:
            require(set(row) == COUNTERS | {"task", "agent", "mode", "prefix"}, "Unexpected session field")
            agent, task, mode = row["agent"], row["task"], row["mode"]
            identity = (agent, task, mode)
            require(identity in expected, f"Invalid or duplicate session {identity}")
            expected.remove(identity)
            require(all(type(row[k]) is int and row[k] >= 0 for k in COUNTERS), "Expected nonnegative counts")
            require(row["correct"] <= 8 and type(row["prefix"]) is bool and
                    (not row["prefix"] or row["correct"] == 0), "Invalid score")
            require(row["cache_reads"] <= row["main_input"] and row["elapsed_ms"] > 0,
                    "Invalid cache or elapsed time")
            require(agent != "codex" or not row["helper_uncached"], "Unexpected Codex helper usage")
            require(mode != "web" or not row["packages"], "MCP package in web control")
            require(row["first_guides"] <= 2 and
                    row["first_terms"] <= row["publisher_terms"] <= possible(tickets[task]) and
                    (row["first_guides"] or not row["first_terms"]),
                    "Impossible first-package coverage")
            if not row["packages"]:
                require(not row["first_guides"] and not row["publisher_terms"], "Evidence without a package")
            order[agent][row["order"]] = (task, mode)
        require(not expected, f"Missing sessions in {key}")
        for agent, positions in order.items():
            require(sorted(positions) == list(range(8 * rep - 7, 8 * rep + 1)), "Invalid session order")
            sequence = [positions[n] for n in sorted(positions)]
            reference = sequence if rep == 1 else sequence[::-1]
            require(orders.setdefault((kind, agent), reference) == reference, "Inconsistent order across rounds")
    require({key[0] for key in seen} == set(wheels), "Missing build")
    require(all((b, k, 3 - r) in seen for b, k, r in seen), "Each task set must have both rounds")
    # Every later build repeats each earlier set. Catch the loss of both rounds at once.
    active = set()
    for build in wheels:
        active.update(k for k, first in FIRST_BUILD.items() if first == build)
        require({k for b, k, r in seen if b == build} == active, f"Unexpected task sets for {build}")


def tokens(row, *, helpers=True):
    main = row["main_input"] - row["cache_reads"] + row["main_output"]
    return main + (row["helper_uncached"] if helpers else 0)


def delta(before, after):
    return f"{100 * (after / before - 1):+.1f}%" if before else "n/a"


def change(a, b, n=1, digits=0, *, percent=True):
    values = f"{a / n:,.{digits}f} → {b / n:,.{digits}f}"
    return values + (f" ({delta(a, b)})" if percent else "")


def paired(rows):
    web = {(r["kind"], r["round"], r["task"]): r for r in rows if r["mode"] == "web"}
    mcp = {(r["kind"], r["round"], r["task"]): r for r in rows if r["mode"] == "mcp"}
    require(web and web.keys() == mcp.keys(), "Unmatched comparison")
    return list(web.values()), [mcp[key] for key in web]


def comparison(label, before, after):
    n = len(before)
    def totals(fn):
        return [sum(map(fn, arm)) for arm in (before, after)]

    score = change(*totals(lambda r: r["correct"]), percent=False)
    counts = change(*totals(tokens), n)
    seconds = change(*totals(lambda r: r["elapsed_ms"]), n * 1000, 2)
    calls = change(*totals(lambda r: r["web_calls"]), percent=False)
    return f"| {label} | {n} | {score} | {counts} | {seconds} | {calls} |"


def replay_table(replay, tasks, rows, before_build, after_build, *, current_requests=False):
    """Match each replay to the first package from the same agent, task and round."""
    keys = ("guides", "terms", "text_bytes", "passages")
    anchor = after_build if current_requests else before_build
    compare_bytes = (before_build, after_build) == ("Selection", "Fields")
    side = 1 if current_requests else 0
    fields = {"task_set", "round", "agent", "task", *keys}
    if compare_bytes:
        fields.add("unchanged")
    baseline = {(r["kind"], r["round"], r["agent"], r["task"]): r for r in rows
                if r["build"] == anchor and r["mode"] == "mcp"}
    require(baseline, "Missing replay baseline")
    for item in replay:
        require(set(item) == fields, "Unexpected replay field")
        identity = (item["task_set"], item["round"], item["agent"], item["task"])
        require(identity in baseline, "Unknown or repeated request")
        saved = baseline.pop(identity)
        for key in keys:
            values = item[key]
            require(len(values) == 2 and all(type(v) is int and v >= 0 for v in values), "Invalid replay count")
        require(item["guides"][side] == saved["first_guides"] and item["terms"][side] == saved["first_terms"],
                "Replay differs from recorded first package")
        task = tasks[item["task_set"]]["tasks"][item["task"]]
        for n, matches in zip(item["guides"], item["terms"]):
            require(n <= 2 and matches <= possible(task) and (n or not matches), "Invalid replay coverage")
        if compare_bytes:
            require(type(item["unchanged"]) is bool and
                    (not item["unchanged"] or all(item[k][0] == item[k][1] for k in keys)),
                    "Inconsistent package comparison")
    require(not baseline, "Missing request from replay")
    path = "fields-recheck.json" if current_requests else REPLAYS[before_build, after_build]
    suffix = f" on {anchor} requests" if compare_bytes else ""
    lines = ["", f"### {before_build} → {after_build}{suffix}", "",
             f"[{len(replay)} saved requests]({path})", ""]
    if compare_bytes:
        count = sum(r["unchanged"] for r in replay)
        lines.extend([f"Both builds returned byte-identical packages on {count}/{len(replay)} requests "
                      "when given the same source bytes and timestamps.", ""])
    lines.extend(["| Set | Guides | Terms | Text bytes | Passages |", "|---|---:|---:|---:|---:|"])
    for kind, name in SETS.items():
        group = [r for r in replay if r["task_set"] == kind]
        if not group:
            continue
        sections = [(name, group)]
        if kind == "heldout":
            sections.append(("↳ Rate-limit headers only", [r for r in group if r["task"] == "headers"]))
        if kind == "integrations":
            sections.append(("↳ Webhook mapping only", [r for r in group if r["task"] == "webhooks"]))
        for label, subset in sections:
            cells = [change(*(sum(r[k][i] for r in subset) for i in (0, 1)), percent=False) for k in keys]
            lines.append("| " + " | ".join([label, *cells]) + " |")
    return lines


def header_table(checks, rows, replay):
    """A complete row must also contain its target, in a retrieved guide."""
    bounds = {(r["build"], r["agent"], r["round"]): (r["first_terms"], r["first_guides"])
              for r in rows if r["build"] in ("Coverage", "Tables") and r["kind"] == "heldout"
              and r["task"] == "headers" and r["mode"] == "mcp"}
    bounds.update({("Replay", r["agent"], r["round"]): (r["terms"][1], r["guides"][1])
                   for r in replay if r["task"] == "headers"})
    for entry in checks:
        require(set(entry) == {"source", "agent", "round", "rows", "labels"}, "Unexpected header data")
        key = entry["source"], entry["agent"], entry["round"]
        require(key in bounds, "Unknown or duplicate header package")
        terms, guides = bounds.pop(key)
        require(type(entry["rows"]) is type(entry["labels"]) is int and
                0 <= entry["rows"] <= terms and 0 <= entry["labels"] <= guides,
                "Impossible table evidence")
    require(not bounds, "Missing header package")
    lines = ["", "## Rate-limit header evidence", "",
             "Each [first package](header-rows.json) can contribute eight complete definition rows and "
             "two column headings. A row counts when a cited span covers its entire original line. "
             "A heading includes the column names and alignment rule. The replay used the earlier "
             "agents’ exact requests. Live sessions allowed new wording.", "",
             "| Run | Packages | Complete rows | Column headings |", "|---|---:|---:|---:|"]
    for source, label in [("Coverage", "Coverage live"), ("Replay", "Tables replay"), ("Tables", "Tables live")]:
        group = [r for r in checks if r["source"] == source]
        if n := len(group):
            lines.append(f"| {label} | {n} | {sum(r['rows'] for r in group)}/{8*n} | "
                         f"{sum(r['labels'] for r in group)}/{2*n} |")
    return lines


def integration_table(checks, rows, replay):
    """Compare first-package evidence with fixed queries and in live sessions."""
    tests = {"webhooks": ("Webhook header names", 3), "hooks": ("Events in complete rows", 4)}
    expected = {(r["build"], r["agent"], r["task"], r["round"]): (r["first_terms"], r["first_guides"])
                for r in rows if r["build"] in ("Tables", "Selection") and r["mode"] == "mcp"
                and r["kind"] == "integrations" and r["task"] in tests}
    expected.update({("Replay", r["agent"], r["task"], r["round"]): (r["terms"][1], r["guides"][1])
                     for r in replay if r["task_set"] == "integrations" and r["task"] in tests})
    stages = {"Tables": "Tables live", "Replay": "Selection replay", "Selection": "Selection live"}
    require(checks.keys() == stages.keys(), "Missing integration comparison")
    for stage, entries in checks.items():
        for item in entries:
            require(set(item) == {"agent", "task", "round", "openai", "anthropic"}, "Unexpected evidence field")
            key = stage, item["agent"], item["task"], item["round"]
            require(key in expected, "Unknown or duplicate integration package")
            terms, guides = expected.pop(key)
            values = [item[k] for k in ("openai", "anthropic")]
            limit = tests[item["task"]][1]
            require(all(type(v) is int and 0 <= v <= limit for v in values)
                    and sum(values) <= terms and sum(bool(v) for v in values) <= guides,
                    "Impossible integration evidence")
    require(not expected, "Missing integration package")
    lines = ["", "## Webhook and lifecycle evidence", "",
             "The [Tables](integration-evidence.json) and [Selection](selection-evidence.json) checks "
             "use the first package. They count three webhook header names per reference page and "
             "four event names per page in fully cited rows of the first lifecycle table. Two events "
             "can share a row. Replay holds the Tables requests fixed. Live sessions use each "
             "agent’s own wording. The answer score is separate.", "",
             "| Check · run | OpenAI | Anthropic | Combined | Codex | Claude Code |", "|---|---:|---:|---:|---:|---:|"]
    for task, (label, limit) in tests.items():
        for stage, name in stages.items():
            subset = [v for v in checks[stage] if v["task"] == task]
            n = len(subset) * limit
            a, b = (sum(r[k] for r in subset) for k in ("openai", "anthropic"))
            agents = [sum(r["openai"] + r["anthropic"] for r in subset if r["agent"] == agent)
                      for agent in AGENTS]
            lines.append(f"| {label} · {name} | {a}/{n} | {b}/{n} | {a+b}/{2*n} | "
                         f"{agents[0]}/{n} | {agents[1]}/{n} |")
    return lines


def field_table(checks, rows, replay):
    """Separate lexical matches from a complete statement linking the event and delivery IDs."""
    stages = {"Selection": "Selection live", "Replay": "Fields replay", "Fields": "Fields live"}
    require(checks.keys() == stages.keys(), "Missing webhook field comparison")
    expected = {(r["build"], r["agent"], r["round"]): (r["first_terms"], r["first_guides"])
                for r in rows if r["build"] in ("Selection", "Fields") and r["mode"] == "mcp"
                and r["kind"] == "integrations" and r["task"] == "webhooks"}
    expected.update({("Replay", r["agent"], r["round"]): (r["terms"][1], r["guides"][1])
                     for r in replay if r["task_set"] == "integrations" and r["task"] == "webhooks"})
    lines = ["", "## Webhook JSON field evidence", "",
             "Each [first package](fields-evidence.json) can supply six header names, one OpenAI event "
             "type and one standalone Anthropic `id`. The final column requires the complete line "
             "linking the event’s `id` to `webhook-id` on the pinned Anthropic page. This extra "
             "check does not affect the eight answer checks. Replay reuses the Selection requests.", "",
             "| Run | Headers | Event type | Standalone `id` | ID linked to header |", "|---|---:|---:|---:|---:|"]
    flags = {"event", "standalone_id", "id_definition"}
    for stage, label in stages.items():
        entries = checks[stage]
        for item in entries:
            require(set(item) == {"agent", "round", "openai", "anthropic", *flags}, "Unexpected webhook field")
            key = stage, item["agent"], item["round"]
            require(type(item["round"]) is int and key in expected, "Unknown or duplicate webhook package")
            terms, guides = expected.pop(key)
            a, b = item["openai"], item["anthropic"]
            require(all(type(item[k]) is bool for k in flags) and type(a) is type(b) is int
                    and 0 <= a <= 3 and 0 <= b <= 3
                    and a + b + item["event"] + item["standalone_id"] == terms
                    and bool(a or item["event"]) + bool(b or item["standalone_id"]) <= guides
                    and (not item["id_definition"] or (b and item["standalone_id"])),
                    "Impossible webhook field evidence")
        n = len(entries)
        headers = sum(r["openai"] + r["anthropic"] for r in entries)
        counts = [sum(r[k] for r in entries) for k in ("event", "standalone_id", "id_definition")]
        lines.append(f"| {label} | {headers}/{6*n} | {counts[0]}/{n} | {counts[1]}/{n} | {counts[2]}/{n} |")
    require(not expected, "Missing webhook field package")
    return lines


def round_report(tasks, measurements):
    """One offline record per round, showing every pair without quoting any reply."""
    validate(tasks, measurements)
    lines = ["# Documentation benchmark rounds", "", "[Summary tables](RESULTS.md) · "
             "[Method](README.md) · [Session counters](measurements.json)", "",
             "Newest builds first. Read web only → web plus MirrorArc. Each reply has eight checks. "
             "Tokens include output and reported helpers, excluding cache reads. Time includes launch "
             "and all tool calls. The last column counts target terms in excerpts from the expected "
             "pages in the first package. A dash means no package was returned.", ""]
    for g in reversed(measurements["rounds"]):
        kind = g["task_set"]
        lines.extend([f"## {g['build']} · {SETS[kind]} · Round {g['round']}", "",
                      "| Ticket and agent | Correct | Web calls | Uncached tokens | Seconds | Terms |",
                      "|---|---:|---:|---:|---:|---:|"])
        by_key = {(r["task"], r["agent"], r["mode"]): r for r in g["sessions"]}
        for name, task in tasks[kind]["tasks"].items():
            for agent, client in AGENTS.items():
                a, b = [by_key[name, agent, mode] for mode in ("web", "mcp")]
                terms = f"{b['first_terms']}/{possible(task)}" if b["packages"] else "—"
                lines.append(f"| {task['title']} · {client} | {a['correct']} → {b['correct']} | "
                             f"{a['web_calls']} → {b['web_calls']} | {tokens(a):,} → {tokens(b):,} | "
                             f"{a['elapsed_ms']/1000:.3f} → {b['elapsed_ms']/1000:.3f} | {terms} |")
        lines.append("")
    return "\n".join(lines)


def render(tasks, measurements, replays, header_checks, integration_checks, field_checks, recheck):
    validate(tasks, measurements)
    groups = measurements["rounds"]
    builds = list(measurements["wheels"])
    latest = builds[-1]
    rows = [{**row, "round": g["round"], "build": g["build"], "kind": g["task_set"]}
            for g in groups for row in g["sessions"]]

    def select(build, kind, agent=None, task=None, rep=None):
        return [r for r in rows if r["build"] == build and r["kind"] == kind
                and (agent is None or r["agent"] == agent) and (task is None or r["task"] == task)
                and (rep is None or r["round"] == rep)]

    def header(label):
        return [f"| {label} | Pairs | Correct | Uncached tokens | Seconds | Web calls |",
                "|---|---:|---:|---:|---:|---:|"]

    lines = ["# Documentation MCP results", "", "[Method and findings](README.md) · "
             "[Every paired run](ROUNDS.md) · [Measured sessions](measurements.json) · "
             "[Prompts and answer keys](tasks.json)", "",
             f"{len(rows)} sessions across {len(groups)} rounds and {len(builds)} builds. "
             "Each pair runs one ticket with the same agent in both modes.", "",
             "Read each row from web only to web plus MirrorArc, except in the build comparisons. "
             "Checks and native web calls are totals. Each session has eight checks. Tokens and "
             "seconds are means per session. Percentages use unrounded totals. Negative means less.", "",
             f"## {latest} compared with web only", "", *header("Task set and agent")]
    for kind, name in SETS.items():
        for agent, client in AGENTS.items():
            subset = select(latest, kind, agent)
            if subset:
                lines.append(comparison(f"{name} · {client}", *paired(subset)))
    earlier = {g["task_set"] for g in groups if g["build"] != latest}
    if earlier and earlier != SETS.keys():
        for agent, client in AGENTS.items():
            subset = [r for r in rows if r["build"] == latest and r["agent"] == agent and r["kind"] in earlier]
            lines.append(comparison(f"All repeated tasks · {client}", *paired(subset)))
    for agent, client in AGENTS.items():
        subset = [r for r in rows if r["build"] == latest and r["agent"] == agent]
        lines.append(comparison(f"All tested sets · {client}", *paired(subset)))

    lines.extend(["", "## Consistency and helper usage", "",
                  "Each win compares one ticket and repetition. Ties are excluded from the win count. "
                  "Main and helper figures are uncached tokens per session. Codex reports one total.", "",
                  "| Set and agent | Token wins | Time wins | Main model | Helpers |",
                  "|---|---:|---:|---:|---:|"])
    for kind, name in SETS.items():
        for agent, client in AGENTS.items():
            subset = select(latest, kind, agent)
            if not subset:
                continue
            a, b = paired(subset)
            n = len(a)
            def wins(fn):
                return sum(fn(x) > fn(y) for x, y in zip(a, b))

            main = change(*(sum(tokens(r, helpers=False) for r in arm) for arm in (a, b)), n)
            helpers = change(*(sum(r["helper_uncached"] for r in arm) for arm in (a, b)), n, percent=False)
            lines.append(f"| {name} · {client} | {wins(tokens)}/{n} | "
                         f"{wins(lambda r: r['elapsed_ms'])}/{n} | {main} | {helpers if agent == 'claude' else '—'} |")

    lines.extend(["", "## Cache reads by round", "",
                  "A smaller input can still leave more uncached tokens if the client records fewer cache reads. "
                  "The share is total cache reads divided by total main input within each mode. "
                  "These figures exclude output and helpers.", "",
                  "| Set · round · agent | Mean input | Cache read share | Mean uncached input |",
                  "|---|---:|---:|---:|"])
    for group in groups:
        if group["build"] != latest:
            continue
        for agent, client in AGENTS.items():
            kind, rep = group["task_set"], group["round"]
            arms = paired(select(latest, kind, agent, rep=rep))
            inputs = [sum(r["main_input"] for r in arm) for arm in arms]
            reads = [sum(r["cache_reads"] for r in arm) for arm in arms]
            uncached = [n - h for n, h in zip(inputs, reads)]
            share = " → ".join(f"{h/n:.1%}" if n else "n/a" for n, h in zip(inputs, reads))
            lines.append(f"| {SETS[kind]} · {rep} · {client} | {change(*inputs, len(arms[0]))} | "
                         f"{share} | {change(*uncached, len(arms[0]))} |")

    lines.extend(["", "## First package and web use", "",
                  "Only MCP sessions count here. A guide match requires the reference URL. The first term "
                  "count checks excerpts from that guide. The second allows any selected page from the "
                  "correct publisher. Both are lexical checks. Web use counts sessions with a native web call.", "",
                  "| Build · set | Both guides | Reference pages | Guide terms | Publisher terms | Used web | Web calls | Packages |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|"])
    for build in builds:
        for kind, name in SETS.items():
            enabled = [r for r in select(build, kind) if r["mode"] == "mcp"]
            if not enabled:
                continue
            n = len(enabled)
            total = sum(possible(tasks[kind]["tasks"][r["task"]]) for r in enabled)
            lines.append(f"| {build} · {name} | {sum(r['first_guides'] == 2 for r in enabled)}/{n} | "
                         f"{sum(r['first_guides'] for r in enabled)}/{2*n} | "
                         f"{sum(r['first_terms'] for r in enabled)}/{total} | "
                         f"{sum(r['publisher_terms'] for r in enabled)}/{total} | "
                         f"{sum(r['web_calls'] > 0 for r in enabled)}/{n} | "
                         f"{sum(r['web_calls'] for r in enabled)} | {sum(r['packages'] for r in enabled)} |")

    require(replays.keys() == REPLAYS.keys(), "Missing replay comparison")
    lines.extend(field_table(field_checks, rows, replays["Selection", "Fields"]))
    lines.extend(header_table(header_checks, rows, replays["Coverage", "Tables"]))
    lines.extend(integration_table(integration_checks, rows, replays["Tables", "Selection"]))
    lines.extend(["", "## Replay of fixed requests", "",
                  "Each comparison holds the first requests, publisher files and budgets fixed. "
                  "Neither agent ran during replay. Text bytes measure the agent view. "
                  "Indented rows show subsets of the preceding task set."])
    for pair in reversed(REPLAYS):
        lines.extend(replay_table(replays[pair], tasks, rows, *pair))
        if pair == ("Selection", "Fields"):
            lines.extend(replay_table(recheck, tasks, rows, *pair, current_requests=True))
    for prior, current in reversed(REPLAYS):
        lines.extend(["", f"## {prior} MCP → {current} MCP", "",
                      "These are separate live trials on common tickets. Search results, model responses, "
                      "cache hits and network latency can change between builds.", "", *header("Task set and agent")])
        for kind, name in SETS.items():
            for agent, client in AGENTS.items():
                a, b = (select(build, kind, agent) for build in (prior, current))
                if a and b:
                    lines.append(comparison(f"{name} · {client}", paired(a)[1], paired(b)[1]))
        common = {g["task_set"] for g in groups if g["build"] == prior}
        for agent, client in AGENTS.items():
            arms = [[r for r in rows if r["build"] == build and r["agent"] == agent
                     and r["kind"] in common and r["mode"] == "mcp"] for build in (prior, current)]
            lines.append(comparison(f"All repeated tasks · {client}", *arms))
            if "integrations" in common:
                webhook_arms = [[r for r in arm if r["task"] == "webhooks"] for arm in arms]
                lines.append(comparison(f"↳ Webhook mapping · {client}", *webhook_arms))

    lines.extend(["", f"## {latest} by task", "", *header("Task and agent")])
    for kind, cohort in tasks.items():
        for task, desc in cohort["tasks"].items():
            for agent, client in AGENTS.items():
                subset = select(latest, kind, agent, task)
                if subset:
                    lines.append(comparison(f"{desc['title']} · {client}", *paired(subset)))

    lines.extend(["", "## Every saved round", "", *header("Build · set · round · agent")])
    for g in groups:
        build, kind, rep = g["build"], g["task_set"], g["round"]
        for agent, client in AGENTS.items():
            subset = select(build, kind, agent, rep=rep)
            lines.append(comparison(f"{build} · {SETS[kind]} · {rep} · {client}", *paired(subset)))

    lines.extend(["", "## Answers below full credit", "",
                  "The strict score stands even when the complete JSON after an introductory sentence "
                  "contains eight correct values.", ""])
    for r in rows:
        if r["correct"] == 8:
            continue
        issue = " The JSON after a preface matched all eight fields." if r["prefix"] else ""
        lines.append(f"- {r['build']} · {SETS[r['kind']]} · round {r['round']} · {AGENTS[r['agent']]} · "
                     f"{r['mode']} · {r['task']} scored {r['correct']}/8.{issue}")
    return "\n".join(lines).rstrip() + "\n"


def latest_web_calls(measurements):
    """Return the latest matched control and MCP totals in agent order."""
    latest = next(reversed(measurements["wheels"]))
    rows = [{**row, "round": g["round"], "kind": g["task_set"]}
            for g in measurements["rounds"] if g["build"] == latest for row in g["sessions"]]
    series = [paired([r for r in rows if r["agent"] == agent]) for agent in AGENTS]
    calls = [[sum(r["web_calls"] for r in arm) for arm in arms] for arms in series]
    return latest, len(rows), len({(r["kind"], r["task"]) for r in rows}), calls


def summary_chart(tasks, measurements):
    """Compare enabled and control sessions on a common web-call scale."""
    validate(tasks, measurements)
    latest, sessions, count, calls = latest_web_calls(measurements)
    peak = max(1, max(map(max, calls)))
    before, after = map(sum, zip(*calls))
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="350" viewBox="0 0 1120 350" '
        'role="img" aria-labelledby="title desc">',
        f'<title id="title">Native web calls with and without MirrorArc · {latest}</title>',
        f'<desc id="desc">In {sessions} sessions on {count} tasks, the agents made {before:,} native web '
        f'calls with web only and {after:,} with MirrorArc. MirrorArc publisher requests are excluded.</desc>',
        '<rect width="1120" height="350" rx="18" fill="#faf8f3"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#1c2240">',
        '<text x="36" y="52" font-size="29" font-weight="700">Native web calls</text>',
        f'<text x="1084" y="51" text-anchor="end" font-size="20" fill="#515872">'
        f'{latest} build  ·  {count} tasks  ·  {sessions} sessions</text>',
        '<path d="M36 79H1084 M560 102V266 M36 291H1084" stroke="#d5d6dc" stroke-width="1.5"/>',
    ]
    for i, (label, pair) in enumerate(zip(AGENTS.values(), calls)):
        x = 36 + 546 * i
        color = "#08766b" if pair[1] <= pair[0] else "#a6391c"
        percent = delta(*pair).replace("-", "−")
        out.append(f'<text x="{x}" y="133" font-size="27" font-weight="700">{label}</text>')
        out.append(f'<text x="{x+498}" y="133" font-size="27" font-weight="700" fill="{color}" '
                   f'text-anchor="end">{percent}</text>')
        for j, (name, ink) in enumerate((("Web only", "#8792b2"), ("With MCP", "#08766b"))):
            y = 178 + 53 * j
            width = round(295 * pair[j] / peak, 2)
            out.append(f'<text x="{x}" y="{y+7}" fill="#464f69" font-size="20">{name}</text>')
            out.append(f'<rect x="{x+129}" y="{y-10}" width="{width}" height="20" rx="4" fill="{ink}"/>')
            out.append(f'<text x="{x+498}" y="{y+8}" text-anchor="end" font-size="23" '
                       f'font-weight="700">{pair[j]:,}</text>')
    out.extend(['<text x="36" y="327" font-size="18" fill="#515872">'
                'Both modes had web access. Counts exclude MirrorArc’s own requests to publishers.</text>',
                '</g>', '</svg>'])
    return "\n".join(out) + "\n"


def chart(tasks, measurements):
    """Compare web calls on a common scale and show the other outcomes beside them."""
    validate(tasks, measurements)
    latest = list(measurements["wheels"])[-1]
    series = []
    for kind, name in SETS.items():
        for agent, client in AGENTS.items():
            rows = [{**row, "round": g["round"], "kind": kind} for g in measurements["rounds"]
                    if g["build"] == latest and g["task_set"] == kind
                    for row in g["sessions"] if row["agent"] == agent]
            if rows:
                a, b = paired(rows)
                series.append((name, client, a, b))
    count = len(series)
    peak = max(1, *(sum(r["web_calls"] for r in arm) for _, _, a, b in series for arm in (a, b)))
    height = 180 + 54 * count
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">Web calls, uncached tokens, time and accuracy for {latest}</title>',
        '<desc id="desc">Each row compares eight web-only sessions with eight sessions using MirrorArc '
        'alongside web tools. The linked results table lists all measurements.</desc>',
        '<rect width="100%" height="100%" rx="16" fill="#f6f9fb"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#15313e">',
        f'<text x="30" y="38" font-weight="700" font-size="24">MirrorArc · {latest} build</text>',
        '<text x="30" y="66" font-size="16">Eight pairs per row, with the same task and agent in each pair</text>',
        '<rect x="705" y="29" width="22" height="9" rx="3" fill="#8397ad"/>',
        '<text x="737" y="39" font-size="16">Web only</text>',
        '<rect x="828" y="29" width="22" height="9" rx="3" fill="#007769"/>',
        '<text x="860" y="39" font-size="16">Web + MirrorArc</text>',
    ]
    for x, title in [(30, "Task set"), (162, "Agent"), (312, "Web calls"), (610, "Uncached tokens"),
                     (782, "Time"), (872, "Checks / 64")]:
        out.append(f'<text x="{x}" y="107" font-weight="700" font-size="16">{title}</text>')
    for i, (name, client, a, b) in enumerate(series):
        y = 119 + 54 * i
        if i % 2 == 0:
            out.append(f'<path d="M30 {y}H1010" stroke="#cbd8df"/>')
            out.append(f'<text x="30" y="{y+33}" font-size="17" font-weight="700">{name}</text>')
        out.append(f'<text x="162" y="{y+33}" font-size="17">{client}</text>')
        for offset, arm, color in [(12, a, "#8397ad"), (29, b, "#007769")]:
            calls = sum(r["web_calls"] for r in arm)
            width = round(230 * calls / peak)
            out.append(f'<rect x="312" y="{y+offset}" width="{width}" height="10" rx="3" fill="{color}"/>')
            out.append(f'<text x="{320+width}" y="{y+offset+10}" font-size="15">{calls}</text>')
        for x, fn in [(677, tokens), (800, lambda r: r["elapsed_ms"])]:
            left, right = (sum(map(fn, arm)) for arm in (a, b))
            color = "#006c61" if right <= left else "#994912"
            out.append(f'<text x="{x}" y="{y+33}" font-size="18" text-anchor="middle" fill="{color}" '
                       f'font-weight="700">{delta(left, right)}</text>')
        grades = " → ".join(str(sum(r["correct"] for r in arm)) for arm in (a, b))
        out.append(f'<text x="920" y="{y+33}" text-anchor="middle" font-size="18">{grades}</text>')
    out.extend([f'<text x="30" y="{height-18}" font-size="15" fill="#375363">'
                'Changes are relative to web only. Uncached tokens include output and reported helpers. '
                'Web calls exclude MCP source fetches.</text>', '</g>', '</svg>'])
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Fail on stale tables without writing")
    mode.add_argument("--score", nargs=2, metavar=("SET", "TASK"), help="Score one new reply from stdin")
    args = parser.parse_args()
    tasks, measurements = [json.loads((FOLDER / f"{name}.json").read_bytes())
                           for name in ("tasks", "measurements")]
    if args.score:
        kind, name = args.score
        if kind not in tasks or name not in tasks[kind]["tasks"]:
            parser.error("Choose a set and task ID from docs/benchmarks/tasks.json")
        print(f'{score(tasks[kind]["tasks"][name], sys.stdin.read())}/8')
        return
    replays = {key: json.loads((FOLDER / path).read_bytes()) for key, path in REPLAYS.items()}
    header_checks = json.loads((FOLDER / "header-rows.json").read_bytes())
    integration_checks = json.loads((FOLDER / "selection-evidence.json").read_bytes())
    require("Tables" not in integration_checks, "Duplicate Tables evidence")
    integration_checks["Tables"] = json.loads((FOLDER / "integration-evidence.json").read_bytes())
    field_checks = json.loads((FOLDER / "fields-evidence.json").read_bytes())
    recheck = json.loads((FOLDER / "fields-recheck.json").read_bytes())
    results = render(tasks, measurements, replays, header_checks, integration_checks, field_checks, recheck)
    for name, output in [("RESULTS.md", results),
                         ("ROUNDS.md", round_report(tasks, measurements)),
                         ("summary.svg", summary_chart(tasks, measurements)),
                         ("overview.svg", chart(tasks, measurements))]:
        path = FOLDER / name
        if args.check:
            if path.read_text(encoding="utf-8") != output:
                raise SystemExit(f"Stale {name}. Run python scripts/report_docs_mcp.py")
        else:
            path.write_text(output, encoding="utf-8")
    if args.check:
        print("Documentation benchmark tables and chart match the saved measurements.")


if __name__ == "__main__":
    main()
