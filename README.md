# demo-template

The skeleton every [Baltic ML](https://balticml.eu) demo starts from. A demo is one public repo
that takes a small model from data to a web page: train, evaluate against simple baselines and a
large model, export, and a dependency-free widget the website vendors.

Demos built this way:

- [support-triage](https://github.com/balticml/support-triage): mmBERT, ONNX in the browser via
  transformers.js.
- [demand-forecasting](https://github.com/balticml/demand-forecasting): XGBoost quantiles, trees
  as JSON evaluated in plain JavaScript.
- [recommendation-engine](https://github.com/balticml/recommendation-engine): EASE item-item
  model and embeddings, ranked in plain JavaScript.
- [pii-redaction](https://github.com/balticml/pii-redaction): mmBERT tagger plus check-digit
  rules, ONNX in the browser.
- [semantic-search](https://github.com/balticml/semantic-search): multilingual MiniLM sentence
  embeddings against BM25, ONNX in the browser.
- [invoice-extraction](https://github.com/balticml/invoice-extraction): mmBERT tagger over pdf.js
  text plus check-digit rules, ONNX in the browser.

## Start a demo

1. Copy this repo and replace the template's own values, all of them in these places:
   - the package directory `src/demo/` and every `demo` import;
   - in `pyproject.toml`: `name`, `description`, `keywords`, `[project.urls]` (Repository, Demo,
     and Model when a model is published), the `demo-train` script, the wheel `packages` path;
   - `web/widget.js` and `web/widget.test.js`, renamed `<name>-widget.js` and
     `<name>-widget.test.js`, and the import in `web/index.html`;
   - `uv lock`.
2. `uv sync`, `uv run pre-commit install`.
3. Fill in the modules in the order the pipeline runs; each has a docstring header with its
   CLI usage, nothing hard-coded that belongs in `configs/*.yaml`. Add each module's script to
   `pyproject.toml` when the module exists, in the pattern
   `<name>-data|train|eval|baseline|export|report`:

| module | job |
|---|---|
| `cli.py`, `config.py`, `files.py` | given: `parser(__doc__)` and `prepare_console()` first in every `main`; a config dataclass from YAML plus `key=value` overrides; run directories and JSON |
| `train.py` | given as a skeleton: one config in, one `runs/<timestamp>-<name>/` out with `config.yaml` and `summary.json`; the demo adds the model |
| `data.py` | download, clean, split; writes `data/` (git-ignored), states the licence |
| `evaluate.py` | metrics on held-out data, every error saved; writes `<run>/eval/*.json` |
| `baseline.py` | the obvious baselines and the large model, same result schema as `evaluate.py` |
| `export.py` | the browser artefact plus a parity check against the training framework |
| `report.py` | README tables generated from `runs/` and `artifacts/`, or from the `results/*.json` copied out of them; nothing typed by hand |
| `web/<name>-widget.js` | the entry: vanilla ES modules, no build step; past a few hundred lines, split by responsibility (pure logic, model, chart, DOM) into sibling modules behind it; `web/index.html` is the dev page |

4. Tests run on a CPU runner in under a minute: a tiny synthetic dataset in `conftest.py`, one
   end-to-end smoke test per stage, parity tests for anything the widget reimplements.
5. Tag releases (`v1.0.0`); the website vendors the widget at a tag, never from `main`.

What a demo adds next to the code:

| path | holds |
|---|---|
| `results/*.json` | committed where the README tables are generated from them: the evaluation and export results (`runs/` and `artifacts/` stay git-ignored) |
| `MODEL_CARD.md` | the Hugging Face model card, when a model is published |
| `scripts/publish-model.ps1` | uploads the export and the card to the Hub and tags the revision the widget pins |
| `scripts/js-parity.mjs` | runs the widget's own code on the export in Node and compares it with Python |

A demo that depends on torch uncomments the CUDA index in `pyproject.toml` and the CPU-wheel
lines in `.github/workflows/ci.yml`.

## README pattern

The sections, in this order:

| section | holds |
|---|---|
| `## The problem` | why a small model, in three sentences |
| `## Results` | the table (small model, baselines, the large model: accuracy or error, latency, size, cost), one paragraph on how it was measured, then what the numbers say, measured only |
| `## Reproduce` | commands, hardware, minutes; ends with `### Development` |
| `## Design` | the decisions and their cost |
| `## How it works` | one line per module |
| `## Limitations` | what the model and the test do not cover |
| `## Licence` | everything used, checked for commercial use |

Numbers in the README and on the website come from a finished run and `*-report`, or they are
"—". Hand-written test data is committed and never trained on; hand-written training data lives
next to it with disjoint content, and the README says both were written by the same person.

The two sections every demo has, filled in from what the demo actually decided and runs:

````markdown
### Development

```bash
uv run ruff check . && uv run ruff format --check .   # lint and format
uv run mypy                                           # strict, src and tests
uv run pytest                                         # synthetic data, CPU, seconds
node --test "web/*.test.js"                           # widget, parity with Python
npx prettier@3.3.3 --check "web/*.js"                 # widget format
npx -p typescript@5.6.3 tsc -p jsconfig.json          # widget JSDoc types
```

CI runs all of them, Python on 3.11 and 3.12 from the lockfile.

## Design

- **<The decision, in a few words.>** What was chosen and why. The cost: what it gives up.
````

One bullet per decision a reader would otherwise question; each names its cost.

## Standard

- `ruff` (lint + format, line length 100, pydocstyle pep257), `mypy --strict` on `src` and
  `tests`, `pytest` with strict markers and config, `pre-commit` (ruff, mypy, Prettier).
- Widget: ES modules typed with JSDoc and checked by `tsc --checkJs` (`jsconfig.json`),
  formatted by Prettier (`.prettierrc.json`), tested with `node --test`.
- GitHub Actions `ci.yml`: Python 3.11 and 3.12 from `uv.lock` (ruff, mypy, pytest); the widget
  (node tests, Prettier, tsc).
- Pinned dependencies with `uv.lock`; fixed seeds; configs in files.
- Model card on Hugging Face for every published model: data, metrics, intended use, limits,
  licence of the base model.
- Commit messages describe the change. No notebooks with stale outputs.

## Development

The same checks as a demo's, on the template itself:

```bash
uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run pytest
node --test "web/*.test.js"
npx prettier@3.3.3 --check "web/*.js"
npx -p typescript@5.6.3 tsc -p jsconfig.json
```

## Licence

Apache-2.0.
