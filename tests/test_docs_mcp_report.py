# SPDX-License-Identifier: AGPL-3.0-or-later
"""The published tables must be reproducible from closed, content-free counters."""
from __future__ import annotations

import json
from pathlib import Path

import pytest


@pytest.fixture
def report(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    import report_docs_mcp as module

    def read(path):
        return json.loads((module.FOLDER / path).read_bytes())

    replays = {key: read(path) for key, path in module.REPLAYS.items()}
    integrations = read("selection-evidence.json")
    assert set(integrations) == {"Replay", "Selection"}
    integrations["Tables"] = read("integration-evidence.json")
    return (module, read("tasks.json"), read("measurements.json"), replays,
            read("header-rows.json"), integrations, read("fields-evidence.json"), read("fields-recheck.json"))


def test_report_matches_measured_rounds(report):
    module, tasks, measurements, replay, headers, integrations, fields, recheck = report
    results = module.render(tasks, measurements, replay, headers, integrations, fields, recheck)
    assert results == (module.FOLDER / "RESULTS.md").read_text(encoding="utf-8")
    rounds = module.round_report(tasks, measurements)
    assert rounds == (module.FOLDER / "ROUNDS.md").read_text(encoding="utf-8")
    assert rounds.count("\n## ") == len(measurements["rounds"])
    assert module.chart(tasks, measurements) == (module.FOLDER / "overview.svg").read_text(encoding="utf-8")
    assert module.summary_chart(tasks, measurements) == (module.FOLDER / "summary.svg").read_text(encoding="utf-8")
    assert module.tokens(dict(main_input=110, cache_reads=90, main_output=8, helper_uncached=13)) == 41
    assert module.change(120, 90, 3) == "40 → 30 (-25.0%)"
    assert module.delta(0, 1) == "n/a"
    assert module.possible(tasks["original"]["tasks"]["batches"]) == 6
    assert module.possible(tasks["transfer"]["tasks"]["files"]) == 8
    assert "Webhook header names · Selection replay | 12/12 | 12/12 | 24/24" in results
    assert len(replay["Tables", "Selection"]) == 64
    assert len(replay["Selection", "Fields"]) == 80 and len(recheck) == 96
    assert sum(r["unchanged"] for r in replay["Selection", "Fields"]) == 74
    assert sum(r["unchanged"] for r in recheck) == 91
    assert all(r["unchanged"] for r in recheck if r["task_set"] == "interfaces")
    assert "| Selection live | 24/24 | 4/4 | 0/4 | 0/4 |" in results
    assert "| Fields replay | 24/24 | 4/4 | 4/4 | 4/4 |" in results
    assert "All repeated tasks · Codex | 40 |" in results.split("## Selection MCP → Fields MCP")[1]
    assert measurements["rounds"][-1]["task_set"] == "interfaces"
    assert len([r for r in measurements["rounds"] if r["build"] == "Fields"]) == 12
    assert "All repeated tasks · Codex | 32 |" in results.split("## Tables MCP → Selection MCP")[1]
    assert "↳ Webhook mapping · Claude Code | 2 |" in results


def test_summary_uses_latest_measured_calls_in_each_arm(report):
    module, tasks, measurements, *_ = report
    assert module.latest_web_calls(measurements) == ("Fields", 192, 24, [[152, 65], [218, 54]])
    row = next(r for r in measurements["rounds"][-1]["sessions"]
               if r["agent"] == "codex" and r["mode"] == "web")
    row["web_calls"] += 1
    summary = module.summary_chart(tasks, measurements)
    assert "371 native web calls with web only and 119 with MirrorArc" in summary
    assert ">153</text>" in summary


def test_grade_reply_against_frozen_key(report):
    module, tasks, *_ = report
    task = tasks["original"]["tasks"]["batches"]
    payload = {"openai": ["50,000", 200, "2", " `custom_id` "], "anthropic": task["key"][1][:]}
    answer = json.dumps(payload)
    assert module.score(task, f"```json\n{answer}\n```") == 8
    assert module.score(task, "Preface\n" + answer) == 0
    assert module.score(task, "[]") == 0
    payload["anthropic"][2] = True
    payload["openai"][3] = "CUSTOM_ID"
    assert module.score(task, json.dumps(payload)) == 6
    assert module.score(task, '{"openai": [50000, null, 2]}') == 2


@pytest.mark.parametrize("fault,reason", [
    ("extra", "Unexpected session field"), ("duplicate", "duplicate session"),
    ("missing", "Missing sessions"), ("control", "web control"),
    ("overcount", "cache or elapsed"), ("grade", "Invalid score"),
    ("prompt", "Prompt differs"), ("order", "Invalid session order"),
    ("round", "both rounds"), ("replay", "Replay differs"),
    ("coverage", "Impossible first-package"), ("orphan", "Evidence without a package"),
    ("table_replay", "Replay differs"), ("lost_request", "Missing request from replay"),
    ("whole_rows", "Impossible table evidence"), ("lost_header", "Missing header package"),
    ("lost_set", "Unexpected task sets"),
    ("recheck", "Replay differs"), ("false_identity", "Inconsistent package comparison"),
    ("lost_field", "Missing webhook field package"), ("false_id", "Impossible webhook field evidence"),
    ("numeric_flag", "Impossible webhook field evidence"), ("missing_stage", "Missing webhook field comparison"),
    ("duplicate_id", "duplicate webhook package"), ("changed_replay", "Replay differs"),
    ("lost_selection", "Missing integration package"), ("lost_stage", "Missing integration comparison"),
    ("duplicate_webhook", "duplicate integration package"), ("selection_replay", "Invalid replay coverage"),
])
def test_invalid_measurements_are_rejected(report, fault, reason):
    module, tasks, measurements, replay, headers, integrations, fields, recheck = report
    rows = measurements["rounds"][0]["sessions"]
    row = next(r for r in rows if r["mode"] == "web")
    if fault == "extra":
        row["answer"] = "This synthetic reply must never enter a public record."
    elif fault == "duplicate":
        rows.append(row)
    elif fault == "missing":
        rows.pop()
    elif fault == "control":
        row["packages"] = 1
    elif fault == "overcount":
        row["cache_reads"] = row["main_input"] + 1
    elif fault == "grade":
        row["correct"] = 9
    elif fault == "prompt":
        tasks["original"]["tasks"]["batches"]["prompt"] += " changed"
    elif fault == "order":
        row["order"] = 0
    elif fault == "round":
        measurements["rounds"].pop(0)
    elif fault == "lost_set":
        del measurements["rounds"][-2:]
    elif fault == "coverage":
        row["publisher_terms"] = 9
    elif fault == "orphan":
        row["publisher_terms"] = 1
    elif fault == "replay":
        replay["Compact", "Coverage"][0]["terms"][0] += 1
    elif fault == "table_replay":
        replay["Coverage", "Tables"][0]["guides"][0] = 0
    elif fault == "lost_request":
        replay["Coverage", "Tables"].pop()
    elif fault == "whole_rows":
        headers[0]["rows"] = 9
    elif fault == "lost_header":
        headers.pop()
    elif fault == "recheck":
        recheck[-1]["terms"][1] += 1
    elif fault == "false_identity":
        recheck[0]["unchanged"] = True
        recheck[0]["text_bytes"][0] = recheck[0]["text_bytes"][1] + 1
    elif fault == "lost_field":
        fields["Fields"].pop()
    elif fault == "false_id":
        fields["Selection"][0]["id_definition"] = True
    elif fault == "numeric_flag":
        fields["Replay"][0]["standalone_id"] = 1
    elif fault == "missing_stage":
        fields.pop("Replay")
    elif fault == "duplicate_id":
        fields["Replay"].append(fields["Replay"][0])
    elif fault == "changed_replay":
        replay["Selection", "Fields"][0]["terms"][0] += 1
    elif fault == "lost_selection":
        integrations["Selection"].pop()
    elif fault == "lost_stage":
        integrations.pop("Replay")
    elif fault == "duplicate_webhook":
        integrations["Replay"].append(next(v for v in integrations["Replay"] if v["task"] == "webhooks"))
    elif fault == "selection_replay":
        replay["Tables", "Selection"][0]["guides"][1] = 0
        replay["Tables", "Selection"][0]["terms"][1] = 1
    with pytest.raises(ValueError, match=reason):
        module.render(tasks, measurements, replay, headers, integrations, fields, recheck)


def test_integration_diagnostic_requires_complete_valid_records(report):
    module = report[0]
    rows = [dict(agent="codex", task="webhooks", round=1, build="Tables", mode="mcp",
                 kind="integrations", first_terms=5, first_guides=2)]
    record = dict(agent="codex", task="webhooks", round=1, openai=3, anthropic=3)
    with pytest.raises(ValueError, match="Impossible integration evidence"):
        module.integration_table({"Tables": [record], "Selection": [], "Replay": []}, rows, [])
    with pytest.raises(ValueError, match="Missing integration package"):
        module.integration_table({"Tables": [], "Selection": [], "Replay": []}, rows, [])
