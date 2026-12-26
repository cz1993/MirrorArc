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
    return (module, read("tasks.json"), read("measurements.json"), replays,
            read("header-rows.json"), read("integration-evidence.json"))


def test_report_matches_measured_rounds(report):
    module, tasks, measurements, replay, headers, integrations = report
    results = module.render(tasks, measurements, replay, headers, integrations)
    assert results == (module.FOLDER / "RESULTS.md").read_text(encoding="utf-8")
    rounds = module.round_report(tasks, measurements)
    assert rounds == (module.FOLDER / "ROUNDS.md").read_text(encoding="utf-8")
    assert rounds.count("\n## ") == len(measurements["rounds"])
    assert module.chart(tasks, measurements) == (module.FOLDER / "overview.svg").read_text(encoding="utf-8")
    assert module.tokens(dict(main_input=110, cache_reads=90, main_output=8, helper_uncached=13)) == 41
    assert module.change(120, 90, 3) == "40 → 30 (-25.0%)"
    assert module.delta(0, 1) == "n/a"
    assert module.possible(tasks["original"]["tasks"]["batches"]) == 6
    assert module.possible(tasks["transfer"]["tasks"]["files"]) == 8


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
])
def test_invalid_measurements_are_rejected(report, fault, reason):
    module, tasks, measurements, replay, headers, integrations = report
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
    with pytest.raises(ValueError, match=reason):
        module.render(tasks, measurements, replay, headers, integrations)


def test_integration_diagnostic_requires_complete_valid_records(report):
    module = report[0]
    rows = [dict(agent="codex", task="webhooks", round=1, build="Tables", mode="mcp",
                 kind="integrations", first_terms=5, first_guides=2)]
    record = dict(agent="codex", task="webhooks", round=1, openai=3, anthropic=3)
    with pytest.raises(ValueError, match="Impossible integration evidence"):
        module.integration_table([record], rows)
    with pytest.raises(ValueError, match="Missing integration package"):
        module.integration_table([], rows)
