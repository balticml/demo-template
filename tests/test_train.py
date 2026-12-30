from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from demo.files import read_json
from demo.train import TrainConfig, main, run


def test_run_writes_its_config_and_summary(tmp_path: Path) -> None:
    run_dir = run(TrainConfig(name="demo", seed=7, runs_dir=str(tmp_path)))
    assert run_dir.name.endswith("-demo")
    assert yaml.safe_load((run_dir / "config.yaml").read_text(encoding="utf-8"))["seed"] == 7
    assert read_json(run_dir / "summary.json") == {"name": "demo", "seed": 7}


def test_shipped_config_runs_from_the_command_line(tmp_path: Path) -> None:
    main(["--config", "configs/smoke.yaml", "--set", f"runs_dir={tmp_path.as_posix()}"])
    assert [p.name.split("-", 2)[2] for p in tmp_path.iterdir()] == ["smoke"]


def test_help_keeps_the_usage_lines(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        main(["--help"])
    assert "\n    demo-train --config configs/smoke.yaml\n" in capsys.readouterr().out
