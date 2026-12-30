from __future__ import annotations

from pathlib import Path

from demo.files import new_run_dir, read_json, write_json


def test_run_dir_is_named_after_the_run(tmp_path: Path) -> None:
    run = new_run_dir(tmp_path / "runs", "demo")
    assert run.is_dir()
    assert run.name.endswith("-demo")


def test_json_round_trips_unicode(tmp_path: Path) -> None:
    path = tmp_path / "eval" / "summary.json"
    write_json(path, {"city": "Gdańsk", "score": 0.5})
    assert read_json(path) == {"city": "Gdańsk", "score": 0.5}


def test_json_is_written_with_lf_line_ends(tmp_path: Path) -> None:
    path = tmp_path / "summary.json"
    write_json(path, {"a": [1, 2]})
    assert b"\r\n" not in path.read_bytes()
