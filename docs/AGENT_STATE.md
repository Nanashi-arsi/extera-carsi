# AGENT_STATE

## Phase
- CArsi v1.0.0: alib removed; dunder __requirements__ fixed; ui.* dialogs.

## Last commit
- `a074909` fix: use real exteraGram SDK imports (base_plugin/ui.settings/alib).

## Known facts
- Metadata dunder fixed: `__requirements__ = []` (was bare `requirements`).
- alib dependency removed (ModuleNotFoundError: alib). UI now uses `ui.input`
  / `ui.alert` / `ui.confirm`; settings via `ui.settings` (Header/Input/Text).
- No `exteragram.*`/`alib` imports. `CArsi(BasePlugin)`, hook in `on_plugin_load`.
- Calculator logic + tests unchanged (10 pass). `carsi.plugin` compiles, UTF-8.
- New sha256 `53e1b8a631d301c593c930d6db50bc22446eb7fe88f0bd7753264916a35d665b`, 7617 B.
- `extera-plugins.json` updated. Release v1.0.0 exists; asset not attached
  (uploads.github.com egress-blocked). PR #1 open.

## Open questions
- ui.* dialog signatures (`ui.input`/`ui.alert`/`ui.confirm`) assumed — verify.

## Next step
- Commit + push; attach corrected .plugin to Release v1.0.0 from unblocked host.
