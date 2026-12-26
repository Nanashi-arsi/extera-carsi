# extera-carsi

exteraGram plugin **CArsi** — a BottomSheet calculator for resellers.

## Plugin metadata
- **id**: `carsi` · **name**: `CArsi` · **author**: `Nanashi-Arsi`
- **version**: `1.0.0` · **sdk_version**: `>=1.4.4.3` · **app_version**: `>=12.5.1`

## Usage
- Trigger: send the configured command (default `.table`) in any chat, or open
  the **CArsi** item from the chat action menu. A BottomSheet opens.
- In the multiline field, enter items, one per line:
  `Name: buy 400, sell 800, qty 10`
- Press **Calculate** to render a Markdown table (item, buy, sell, qty, cost,
  revenue, profit, margin) plus totals (sum profit, avg margin, best item)
  inside the BottomSheet. Results are never sent to the current chat.
- **Save to Saved Messages** optionally sends the result to `me.id` only.

## Config
- The command is stored in plugin config and editable from Settings → **Command**.

## Files
- `plugin.py` — exteraGram Plugin SDK wiring (hooks, menu, BottomSheet UI).
- `carsi_calc.py` — pure Python calculator logic (no SDK, no network).
- `tests/test_carsi_calc.py` — unit tests for the calculator.
