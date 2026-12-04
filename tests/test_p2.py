"""Regression tests for the P2 hardening and interoperability work.

Covered:
- stats --json on an empty timeline returns JSON;
- list --metrics actually toggles the metrics column;
- invalid URIs, non-finite numbers and negative shots are rejected;
- CSV formula injection is neutralised;
- malformed input produces a clean error, not a traceback;
- schema.org Dataset/Event structure, PROV-O dates/used/informedBy;
- RO-Crate 1.3 metadata;
- LaTeX/Markdown no longer truncate descriptions.
"""

import json
import os
import tempfile

from typer.testing import CliRunner

from research_timeline.cli import (
    app,
    export_csv,
    export_jsonld,
    export_markdown,
    export_prov,
    export_ro_crate,
)

runner = CliRunner()


def _tmp_path():
    return os.path.join(tempfile.mkdtemp(), "tl.json")


def _event(event_id="T1", **extra):
    event = {
        "id": event_id,
        "type": event_id,
        "date": "2026-01-01",
        "description": "Event",
    }
    event.update(extra)
    return event


def _doc(events, **overrides):
    doc = {
        "project": {"name": "P", "description": "D", "domain": "quantum"},
        "author": {
            "name": "A",
            "affiliation": "independent",
            "background": "none",
            "ai_role": "co_pilot",
        },
        "events": events,
        "created_at": "2026-01-01",
        "updated_at": "2026-01-01",
        "version": "1.0",
    }
    doc.update(overrides)
    return doc


def _write(path, events, **overrides):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(_doc(events, **overrides), f)
    return path


def test_stats_json_empty_timeline():
    path = _write(_tmp_path(), [])
    r = runner.invoke(app, ["stats", "--json", "--file", path])
    assert r.exit_code == 0
    data = json.loads(r.stdout)
    assert data["events"] == 0
    assert data["by_type"] == {}


def test_list_metrics_toggle():
    path = _write(_tmp_path(), [_event(metrics={"z_score": 5.0})])
    plain = runner.invoke(app, ["list", "--file", path])
    metrics = runner.invoke(app, ["list", "--metrics", "--file", path])
    assert plain.exit_code == 0 and metrics.exit_code == 0
    assert "z_score" not in plain.stdout
    assert "z_score" in metrics.stdout


def test_validate_rejects_invalid_uri():
    path = _write(
        _tmp_path(),
        [_event(evidence={"data_links": ["not a uri"]})],
    )
    r = runner.invoke(app, ["validate", "--file", path])
    assert r.exit_code == 1
    assert "invalid uri" in r.stdout.lower()


def test_validate_rejects_non_finite_metric():
    path = _tmp_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(_doc([_event(metrics={"z_score": float("nan")})]), f)
    r = runner.invoke(app, ["validate", "--file", path])
    assert r.exit_code == 1
    assert "non-finite" in r.stdout.lower()


def test_validate_rejects_negative_shots():
    path = _write(_tmp_path(), [_event(metrics={"shots": -1})])
    r = runner.invoke(app, ["validate", "--file", path])
    assert r.exit_code == 1
    assert ">= 0" in r.stdout


def test_csv_formula_injection_neutralised():
    content = export_csv(_doc([_event(description='=HYPERLINK("http://evil","click")')]))
    assert "'=HYPERLINK" in content


def test_export_malformed_input_is_clean():
    path = _tmp_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump([], f)
    r = runner.invoke(app, ["export", "--format", "csv", "--file", path])
    assert r.exit_code == 1
    assert "root must be" in r.stdout.lower()
    assert "Traceback" not in r.stdout


def test_export_invalid_event_is_clean():
    path = _write(_tmp_path(), [{}])
    r = runner.invoke(app, ["export", "--format", "csv", "--file", path])
    assert r.exit_code == 1
    assert "not valid" in r.stdout.lower()
    assert "Traceback" not in r.stdout


def test_jsonld_is_dataset_with_orcid_and_property_value():
    doc = _doc([_event(metrics={"z_score": 5.0})])
    doc["author"]["orcid"] = "https://orcid.org/0000-0000-0000-0000"
    data = json.loads(export_jsonld(doc))
    assert data["@type"] == "Dataset"
    assert data["author"]["sameAs"] == "https://orcid.org/0000-0000-0000-0000"
    event = data["hasPart"][0]
    assert any(
        isinstance(item, dict) and item.get("@type") == "PropertyValue"
        for item in event["identifier"]
    )


def test_prov_datetime_used_and_informed_by():
    doc = _doc([
        _event("T1", evidence={"git_commit": "abc1234"}),
        _event("T2", date="2026-01-02"),
    ])
    data = json.loads(export_prov(doc))
    activities = [x for x in data["@graph"] if x.get("@type") == "prov:Activity"]
    assert activities[0]["prov:startedAtTime"]["@type"] == "xsd:dateTime"
    assert "prov:used" in activities[0]
    assert activities[1]["prov:wasInformedBy"] == activities[0]["@id"]


def test_ro_crate_metadata():
    data = json.loads(export_ro_crate(_doc([_event()])))
    assert data["@context"] == "https://w3id.org/ro/crate/1.3/context"
    root = next(x for x in data["@graph"] if x.get("@id") == "./")
    assert root["@type"] == "Dataset"
    assert len(root["hasPart"]) == 1
    descriptor = next(
        x for x in data["@graph"] if x.get("@id") == "ro-crate-metadata.json"
    )
    assert descriptor["conformsTo"]["@id"] == "https://w3id.org/ro/crate/1.3"


def test_markdown_does_not_truncate_description():
    description = "x" * 100
    content = export_markdown(_doc([_event(description=description)]))
    assert description in content
