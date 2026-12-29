# AskSolver Bot

[简体中文](README.md) · [Status](docs/STATUS.md) · [Documentation](docs/README.md) · [Contribute](CONTRIBUTING.md#english)

AskSolver Bot contains the independent practice-opponent runtime, offline evaluation and product adapters for AskSolver. It chooses actions from its own cards and public game events. It is **not** a postflop solver and does not claim GTO play. The [Windows workbench](https://github.com/tyRant-yun/AskSolver/releases/latest) and [CFR/DCFR solver research](https://github.com/tyRant-yun/AskSolver-Core) live in separate repositories.

| Area | Evidence and limits |
| --- | --- |
| `submission/hu_bot/v2_*` | Frozen five-file HU policy core v2.2.2 final-r9, pinned by [file hashes](provenance/baseline.json). |
| `adapters/riverline` | Bounded JSONL adapter for product integration. The local worker does not connect to a competition platform. |
| `sixmax_bot` and `adapters/riverline_sixmax` | Separate 100 BB six-max reference `sixmax-reference/0.2`, with a [limited baseline check](docs/task-packs/sixmax-baseline-v02-2026-11-28.md), not a certification of playing strength or a feature of the Windows HU preview. |
| `policy_core`, `lab`, `tests` and `tools` | Policy-component development, offline experiments and regression tests. See [status](docs/STATUS.md) to distinguish verified behavior from work in progress. |

## Run checks from the repository root

```powershell
py -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
.venv/Scripts/python.exe -m pytest -q --import-mode=importlib tests/test_riverline_adapter_depth.py
.venv/Scripts/python.exe scripts/package-core.py
.venv/Scripts/python.exe adapters/riverline/worker.py build/core
```

The last command starts a local worker that waits for JSONL input. Policy changes require a new version, new fingerprints and product integration checks. The six-max reference [uses its own package](docs/task-packs/sixmax-bot-2026-11-28.md) and does not replace the HU core.

The full offline suite also exercises the workbench rules oracle and TypeScript contracts. In a clean clone of [AskSolver](https://github.com/tyRant-yun/AskSolver), run `npm ci` and `npm run rules:setup`. Back in the Bot checkout, run `.venv/Scripts/python.exe -m pytest -q`. The default product path is a sibling clone named `asksolver`. Set `ASKSOLVER_PRODUCT_ROOT` explicitly if your product clone is elsewhere. For the historical B01/B02a checks, set `RIVERLINE_HU_PIO_PRODUCT_ROOT` to the fixed product checkout with the [recorded inputs](lab/hu_pio_v1/README.md).

## Build with us

We welcome policy improvements, practice-opponent work, offline evaluation, documentation, translation and independent reproduction. Start with the [contributing guide](CONTRIBUTING.md#english), discuss ideas in the main project's [Discussions](https://github.com/tyRant-yun/AskSolver/discussions), track concrete defects or tasks in [Bot Issues](https://github.com/tyRant-yun/AskSolver-Bot/issues), and explore the [project roadmap](https://github.com/tyRant-yun/AskSolver/blob/main/ROADMAP.md). Small fixes can go directly to a PR; discuss major designs first.

## Development and evidence

See the [development queue](docs/DEVELOPMENT.md), [historical baselines](docs/archive/README.md), [research records](reports/README.md) and [third-party notices](THIRD_PARTY_NOTICES.md). First-party program code is licensed under [AGPL-3.0-or-later](LICENSE); see the [licensing scope](LICENSE-SCOPE.md) for separate data and third-party material.
