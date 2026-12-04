"""Regression tests for the pyOpenSci review fixes.

Covered:
- export refuses to overwrite the input timeline;
- duplicate event IDs are rejected by validate/edit/remove;
- end_date is validated (format, not before date);
- stats includes end_date in the date window;
- Markdown export escapes literal pipes.
"""

import json
import os
import tempfile
from datetime import date

import pytest
from typer.testing import CliRunner

from research_timeline.cli import app
from research_timeline.models import Event, ResearchTimeline

runner = CliRunner()


def _tmp_path():
    return os.path.join(tempfile.mkdtemp(), "tl.json")


def _init(path):
    result = runner.invoke(app, [
        "init",
        "--name", "Test Project",
        "--desc", "Test description",
        "--author", "Test Author",
        "--output", path,
    ])
    assert result.exit_code == 0, result.stdout
    return path


def _event(event_id, event_date="2026-01-01", **extra):
    event = {
        "id": event_id,
        "type": event_id,
        "date": event_date,
        "description": "Event " + event_id,
    }
    event.update(extra)
    return event


def _write(path, events):
    data = {
        "project": {
            "name": "Test Project",
            "description": "Test description",
            "domain": "quantum",
        },
        "author": {
            "name": "Test Author",
            "affiliation": "independent",
            "background": "none",
            "ai_role": "co_pilot",
        },
        "events": events,
        "created_at": "2026-01-01",
        "updated_at": "2026-01-01",
        "version": "1.0",
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return data


def test_export_refuses_input_overwrite():
    path = _tmp_path()
    _init(path)
    runner.invoke(app, [
        "log", "T0", "--type", "T0", "--desc", "Start", "--file", path,
    ])
    with open(path, "rb") as f:
        before = f.read()

    result = runner.invoke(app, [
        "export", "--format", "csv", "--file", path, "-o", path,
    ])

    assert result.exit_code == 1
    assert "Refusing to overwrite" in result.stdout
    with open(path, "rb") as f:
        assert f.read() == before


def test_validate_duplicate_ids():
    path = _tmp_path()
    _write(path, [_event("T1"), _event("T1")])

    result = runner.invoke(app, ["validate", "--file", path])

    assert result.exit_code == 1
    assert "duplicate id" in result.stdout.lower()


def test_edit_duplicate_id_rejected():
    path = _tmp_path()
    _write(path, [_event("T1"), _event("T1")])

    result = runner.invoke(app, [
        "edit", "T1", "--desc", "New", "--file", path,
    ])

    assert result.exit_code == 1
    assert "ambiguous" in result.stdout.lower()


def test_remove_duplicate_id_rejected():
    path = _tmp_path()
    _write(path, [_event("T1"), _event("T1")])
    with open(path, "rb") as f:
        before = f.read()

    result = runner.invoke(app, [
        "remove", "T1", "--yes", "--file", path,
    ])

    assert result.exit_code == 1
    assert "ambiguous" in result.stdout.lower()
    with open(path, "rb") as f:
        assert f.read() == before


def test_validate_end_date_before_start():
    path = _tmp_path()
    _write(path, [_event("T1", "2026-02-01", end_date="2026-01-01")])

    result = runner.invoke(app, ["validate", "--file", path])

    assert result.exit_code == 1
    assert "before date" in result.stdout


def test_validate_invalid_end_date():
    path = _tmp_path()
    _write(path, [_event("T1", "2026-01-01", end_date="2026-02-30")])

    result = runner.invoke(app, ["validate", "--file", path])

    assert result.exit_code == 1
    assert "end_date" in result.stdout


def test_edit_rejects_end_date_before_start():
    path = _tmp_path()
    _write(path, [_event("T1", "2026-02-01")])

    result = runner.invoke(app, [
        "edit", "T1", "--end-date", "2026-01-01", "--file", path,
    ])

    assert result.exit_code == 1
    assert "before date" in result.stdout


def test_stats_includes_end_date():
    path = _tmp_path()
    _write(path, [
        _event("T1", "2026-01-01", end_date="2026-03-31"),
        _event("T2", "2026-02-01"),
    ])

    result = runner.invoke(app, ["stats", "--json", "--file", path])

    assert result.exit_code == 0
    data = json.loads(result.stdout)
    assert data["date_window"]["start"] == "2026-01-01"
    assert data["date_window"]["end"] == "2026-03-31"
    assert data["date_window"]["days"] == 89


def test_markdown_escapes_pipe():
    path = _tmp_path()
    _write(path, [_event("T1", "2026-01-01", description="baseline | control")])

    result = runner.invoke(app, [
        "export", "--format", "markdown", "--file", path,
    ])

    assert result.exit_code == 0
    assert "baseline \\| control" in result.stdout


def test_export_refuses_hardlink_overwrite():
    """A hard link to the input must be rejected: same inode, not same path."""
    path = _tmp_path()
    _init(path)
    link = path + ".hardlink"
    try:
        os.link(path, link)
    except OSError as exc:
        pytest.skip(f"hard links not available: {exc}")

    with open(path, "rb") as f:
        before = f.read()

    result = runner.invoke(app, [
        "export", "--format", "csv", "--file", path, "-o", link,
    ])

    assert result.exit_code == 1
    assert "Refusing to overwrite" in result.stdout
    with open(path, "rb") as f:
        assert f.read() == before


def test_markdown_normalises_crlf():
    """A Windows-style line break must not split a Markdown table row."""
    path = _tmp_path()
    _write(path, [_event("T1", "2026-01-01", description="riga1\r\nriga2")])

    result = runner.invoke(app, [
        "export", "--format", "markdown", "--file", path,
    ])

    assert result.exit_code == 0
    assert "\r" not in result.stdout
    assert "riga1<br>riga2" in result.stdout


def test_evidence_preserved_in_exports():
    """Doi/data/code links and all job IDs must reach the main exports."""
    path = _tmp_path()
    _write(path, [_event(
        "T1", "2026-01-01", description="evidence check",
        evidence={
            "git_commit": "abc1234",
            "job_ids": ["job1", "job2"],
            "data_links": ["https://doi.org/10.5281/zenodo.1"],
            "code_links": ["https://github.com/Strugiss/research-timeline"],
        },
    )])

    checks = {
        "latex": ["data: https://doi.org/10.5281/zenodo.1", "jobs: job1, job2"],
        "markdown": ["data: https://doi.org/10.5281/zenodo.1", "jobs: job1, job2"],
        "html": ["data: https://doi.org/10.5281/zenodo.1", "jobs: job1, job2"],
        "jsonld": ["https://doi.org/10.5281/zenodo.1", "job1"],
    }
    for fmt, needles in checks.items():
        result = runner.invoke(app, ["export", "--format", fmt, "--file", path])
        assert result.exit_code == 0, result.stdout
        for needle in needles:
            assert needle in result.stdout, (fmt, needle)


def test_event_model_dump_uses_schema_keys():
    event = Event(id="T1", type="T1", date="2026-01-01", description="x")
    data = event.model_dump()
    assert data["type"] == "T1"
    assert data["date"] == date(2026, 1, 1)
    assert "event_type" not in data
    assert "event_date" not in data


def test_research_timeline_rejects_duplicate_ids():
    data = {
        "project": {"name": "P", "description": "D", "domain": "quantum"},
        "author": {"name": "A", "affiliation": "independent", "background": "none", "ai_role": "co_pilot"},
        "events": [
            {"id": "T1", "type": "T1", "date": "2026-01-01", "description": "a"},
            {"id": "T1", "type": "T1", "date": "2026-01-02", "description": "b"},
        ],
    }
    with pytest.raises(ValueError):
        ResearchTimeline(**data)


def test_event_rejects_end_date_before_start():
    with pytest.raises(ValueError):
        Event(id="T1", type="T1", date="2026-02-01", end_date="2026-01-01", description="x")
