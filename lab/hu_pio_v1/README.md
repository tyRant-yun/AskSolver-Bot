# HU Pio B01/B02a diagnostic harness

This is an offline engineering harness, not a new strategy or a strength benchmark.
It calls the product's existing `BotRegistry -> HuWorker -> JSONL worker -> V2Runtime`
and the product's PokerKit0.7.8 helper. It never calls the historical `Engine` match
evaluator, installs dependencies, changes the frozen five files, or admits Pio data.

`baseline` replays 38 public prefixes and checks 103 reference actions, repeats eight
actual worker cases, changes hidden information while keeping the Bot request
identical, and completes 16 synthetic smoke hands using four deck seeds and both
physical button positions. The existing 50,388-decision enumeration is reused by
fixed input hashes, not reported as newly executed. `coverage` only runs the prefix
and routing diagnostics. The candidate frequencies and action EV are never Bot input.

`prices` adds the frozen B02a matrix: 50 legal synthetic 100BB public prefixes,
each enumerated over 1326 private combos and both physical buttons; a below-minimum
199-chip open must be rejected in both rotations. Each legal physical context also
gets six real product-worker checks. The actual frozen routing function is traced
offline; `offGrid`, route, legal action and provisional reference-menu matching are
separate fields. In particular, the off-grid 7.5BB 3bet still uses the 6–11BB corridor.
Non-root enumeration is uniform legal-private-hand coverage, not a conditioned range,
natural reach, frequency fit or strength sample. Reference menus preserve all five
tree identities, keep missing EV unknown, and never supply a strategy to the Bot.

The parent retains full pre-shuffled decks for the rule authority; `observation()`
constructs detached requests from an explicit whitelist. The rule helper's local
seat 1 is the button; the driver maps private cards, public arrays and actors to
physical seats for both button rotations. Actual calls preserve the product service's
history representation, including absent call amounts in BotReply. No history is
silently repaired to improve Bot behavior.

Prepare a clean product checkout at `ed6f233ea9294ba4513dfe10933058a919566f8b` with its ignored research inputs, frozen installed Bot package, clean `verified-bot` copy, Node/tsx and Python environments. Run from this Bot checkout after setting the product path:

```powershell
$env:RIVERLINE_HU_PIO_PRODUCT_ROOT = (Resolve-Path ../riverline-b01).Path
$runs = Join-Path $env:RIVERLINE_HU_PIO_PRODUCT_ROOT '.data/reference-candidates/pio-pack3-20261130/bot-development-plan-v1/runs'
$id = [guid]::NewGuid().ToString('N')
.venv/Scripts/python.exe -B -m lab.hu_pio_v1 baseline --spec lab/hu_pio_v1/specs/baseline.json --output (Join-Path $runs "$id-b01")
.venv/Scripts/python.exe -B -m lab.hu_pio_v1 prices --spec lab/hu_pio_v1/specs/prices.json --output (Join-Path $runs "$id-b02a")
.venv/Scripts/python.exe -B -m pytest -q tests/test_hu_pio_harness.py tests/test_hu_pio_prices.py
```

The checked-in spec describes the historical product. The path override controls
where the existing spec is verified, including the allowed output location.
The research inputs must come from the original local evidence archive.
Both installed and clean diagnostic packages must match the same frozen core.
Product rule/parent/contract/store files and the dependency lock are pinned by
expected hashes as well as product HEAD, so same-commit working-tree drift fails closed.
The clean copy is used only for offline routing inspection: the live product still
uses its own installed package. Historical caches are left untouched, and child
processes disable new Python bytecode writes.

An output must be a new directory below the spec's isolated output root. Receipts
include harness/product file hashes, source revision/worktree status, input spec
identity, actual provider and rule version. Failure produces a failed receipt;
an existing output is refused. Transport timeouts or malformed/stale frames close
the affected process permanently. Product legal fallback remains visible and is
counted; the baseline command rejects unexpected fallback in its smoke hands.

`resources`, `local-value`, `match`, and `summarize` are not implemented in B01.
The price receipt also emits explicit gates for a future single-factor B02b
strategy experiment; it cannot run or install that experiment while D1 is missing.
Future strength experiments require independent opponents, frozen candidates,
paired deck schedules, equal resource budgets and statistical intervals. Synthetic
smoke hands and frequency differences are not strength or EV evidence.

The product task pack `E:/poker_coach/docs/task-packs/hu-pio-bot-strength-2026-11-30.md`
is the single acceptance record, including limitations and failed development runs.
