"""Start a run. The template trains nothing: it writes the run directory a demo's model goes into.

    demo-train --config configs/smoke.yaml
    demo-train --config configs/smoke.yaml --set seed=7

Writes `runs/<timestamp>-<name>/` with `config.yaml` and `summary.json`. The run directory is the
single source of truth for a result.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path

import yaml

from demo.cli import parser, prepare_console
from demo.config import load_config
from demo.files import JsonDict, new_run_dir, write_json


@dataclass
class TrainConfig:
    """Everything a run needs; lives in `configs/*.yaml`."""

    name: str = "run"
    seed: int = 42
    runs_dir: str = "runs"


def run(cfg: TrainConfig) -> Path:
    """Create the run directory with the settings it ran with and its summary."""
    run_dir = new_run_dir(cfg.runs_dir, cfg.name)
    (run_dir / "config.yaml").write_text(yaml.safe_dump(asdict(cfg)), encoding="utf-8")
    summary: JsonDict = {"name": cfg.name, "seed": cfg.seed}
    write_json(run_dir / "summary.json", summary)
    print(f"done -> {run_dir}")
    return run_dir


def main(argv: list[str] | None = None) -> None:
    prepare_console()
    p = parser(__doc__)
    p.add_argument("--config", required=True, help="YAML file, see configs/")
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="override a key")
    a = p.parse_args(argv)
    run(load_config(TrainConfig, a.config, a.set))


if __name__ == "__main__":
    main()
