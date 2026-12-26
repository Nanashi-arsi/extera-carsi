# AGENT_STATE

## Phase
- CArsi plugin v2: Balance input added; PR #1 open (branch active).

## Last commit
- `5d069ab` docs: update AGENT_STATE for CArsi plugin completion.

## Known facts
- Branch `arena/63762f53-extera-carsi` active, from `main` (`b84cf6b`); PR #1 open.
- `carsi_calc.py`: `compute_totals(items, balance=0.0)` now returns cost,
  revenue, profit, remaining, final_balance, avg_margin, best.
- `format_markdown` renders per-item table + **Summary** (Balance, Cost,
  Revenue, Profit, Remaining, Final balance, Avg margin, Best item).
- `plugin.py`: added `Field("Balance", type="number", default=0)` + `_read_number`
  helper; wired into Calculate and Save; results stay in BottomSheet, save→`me.id`.
- Formulas: remaining=balance−cost, profit=revenue−cost, final=balance+profit.
- `tests/test_carsi_calc.py`: 10 tests, all passing; both modules compile.

## Open questions
- Exact exteragram SDK Field/Card API signatures still unverified (no SDK locally).

## Next step
- Commit + push balance feature to PR #1 branch.
